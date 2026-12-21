"""Narração das aulas com a voz da Sarah.

Dois usos:
  - marcar_segmentos(html): chamado pelo gerar_trilha.py. Marca com data-seg cada trecho
    que a Sarah lê, para o player destacar o trecho na tela durante o áudio.
  - python3 ferramentas/narracao.py <repo> [id ...]: grava os MP3 em audio/sarah/<id>.mp3
    e os tempos de cada trecho em audio/sarah/<id>.json. Só regrava a aula cujo texto mudou.
    Precisa de: pip install kokoro-onnx soundfile num2words beautifulsoup4, ffmpeg, e os
    arquivos kokoro-v1.0.onnx e voices-v1.0.bin (github.com/thewh1teagle/kokoro-onnx, releases
    model-files-v1.0) na pasta indicada por KOKORO_DIR (padrão /tmp/kmodel).
Voz: pf_dora (feminina, português do Brasil), modelo neural Kokoro 82M (licença Apache 2.0).
"""
import hashlib, json, os, re, subprocess, sys, tempfile

from bs4 import BeautifulSoup

SELETOR = "h2, h3, p, li, tr, .calc .titulo, summary, .grade > div"


def _pula(el):
    for pai in el.parents:
        if pai.name is None:
            continue
        if pai.has_attr("data-nao-ler") or "player" in (pai.get("class") or []):
            return True
        if pai.name == "details":
            resumo = pai.find("summary")
            pergunta = resumo.get_text(" ", strip=True) if resumo else ""
            if el is not resumo and resumo not in el.parents and (pergunta.endswith("?") or pergunta.lower() == "gabarito"):
                return True  # resposta de exercício: a Sarah lê só a pergunta
    return False


def _texto(el):
    if el.name == "tr":
        if el.find("th") and not el.find("td"):
            return ""  # cabeçalho da tabela
        celulas = [c.get_text(" ", strip=True) for c in el.find_all(["td", "th"], recursive=False)]
        celulas = [c for c in celulas if c]
        if not celulas:
            return ""
        if len(celulas) == 1:
            return celulas[0]
        cab = []
        tabela = el.find_parent("table")
        if tabela:
            linha_cab = tabela.find("tr")
            if linha_cab and linha_cab.find("th") and not linha_cab.find("td"):
                cab = [c.get_text(" ", strip=True) for c in linha_cab.find_all("th")]
        partes = []
        for j, c in enumerate(celulas[1:], start=1):
            numerico = re.search(r"\d", c) and len(c) <= 25 and not re.search(r"[A-Za-zÀ-ú]{4,}", c)
            partes.append(f"{cab[j]}: {c}" if numerico and j < len(cab) and cab[j] else c)
        return celulas[0] + ": " + ". ".join(partes)
    b = el.find("b")
    if el.name == "div" and b is not None:
        resto = el.get_text(" ", strip=True)[len(b.get_text(" ", strip=True)):].strip()
        return b.get_text(" ", strip=True) + ". " + resto
    return el.get_text(" ", strip=True)


def _segmentos(soup):
    art = soup.find(id="conteudo")
    out = []
    for el in art.select(SELETOR):
        if _pula(el):
            continue
        if el.name == "p" and el.find_parent(["li", "td"]):
            continue
        txt = re.sub(r"\s+", " ", _texto(el)).strip()
        if txt:
            out.append((el, txt))
    return out


def marcar_segmentos(html):
    soup = BeautifulSoup(html, "html.parser")
    for el in soup.select("[data-seg]"):
        del el["data-seg"]
    for k, (el, _) in enumerate(_segmentos(soup)):
        el["data-seg"] = str(k)
    return str(soup)


# ---------- texto falado ----------
SIGLAS = {
    "FGTS": "efe gê tê ésse", "HP 12C": "agá pê doze cê", "JP3": "jota pê três", "P-A-G-G-F": "pê, a, gê, gê, efe",
    "QR": "quê érre", "SPIN": "Spin", "CAPITAL": "Capital", "CNP": "cê ene pê", "CRECI": "Creci", "PDF": "pê dê efe",
    "BACEN": "Banco Central", "INCC": "í ene cê cê", "IPCA": "í pê cê a", "CPF": "cê pê efe", "CNPJ": "cê ene pê jota",
    "PJ": "pê jota", "PF": "pê efe", "DF": "dê efe", "TR": "tê érre", "SFH": "ésse efe agá", "ITBI": "í tê bê í",
    "CET": "cê é tê", "BANT": "Bant", "RH": "érre agá", "WhatsApp": "uatsápi", "Kuota": "Cuota", "Drive": "Dráive",
    "online": "onláine", "role-play": "rôul plei", "Coach Selling": "côuch séling", "lead": "líde", "leads": "lídis",
    "follow-up": "follou âp", "Face to Face Selling": "feice tu feice séling",
}


def _n2w(n, **kw):
    from num2words import num2words
    return num2words(n, lang="pt_BR", **kw).replace(",", "")


def _numero(txt):
    """'1.121.000,50' -> palavras."""
    txt = txt.strip()
    if "," in txt:
        inteiro, frac = txt.split(",", 1)
    else:
        inteiro, frac = txt, ""
    inteiro = inteiro.replace(".", "") or "0"
    s = _n2w(int(inteiro))
    if frac:
        frac = frac.rstrip()
        if len(frac) <= 2 and not (len(frac) == 2 and frac.startswith("0")):
            s += " vírgula " + _n2w(int(frac))
        else:
            s += " vírgula " + " ".join(_n2w(int(d)) for d in frac)
    return s


NUM = r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?"


def _dinheiro(m):
    valor, escala = m.group(1), (m.group(2) or "").strip()
    if "," in valor and not escala:
        inteiro, cent = valor.split(",", 1)
        s = _numero(inteiro) + (" real" if inteiro.replace(".", "") == "1" else " reais")
        if int(cent or 0):
            s += " e " + _n2w(int(cent.ljust(2, "0")[:2])) + " centavos"
        return s
    s = _numero(valor)
    if escala == "milhão" and valor != "1":
        escala = "milhões"
    if escala:
        s += " " + escala + (" de" if escala in ("milhão", "milhões", "bilhão", "bilhões") else "")
    return s + " reais"


def _ordinal(m):
    s = _n2w(int(m.group(1)), to="ordinal")
    if m.group(2) == "ª":
        s = " ".join(w[:-1] + "a" if w.endswith("o") else w for w in s.split())
    return s


LETRAS = dict(A="a", B="bê", C="cê", D="dê", E="é", F="efe", G="gê", H="agá", I="i", J="jota", K="cá", L="éle", M="ême",
              N="ene", O="ó", P="pê", Q="quê", R="érre", S="ésse", T="tê", U="u", V="vê", W="dáblio", X="xis", Y="ípsilon", Z="zê")


def _horas(n):
    s = _n2w(n)
    s = re.sub(r"\bum$", "uma", s)
    s = re.sub(r"\bdois$", "duas", s)
    return s + (" hora" if n == 1 else " horas")


def _hora_txt(h, m):
    s = _horas(int(h))
    return s + (" e " + _n2w(int(m)) if m and int(m) else "")


def falar(txt):
    t = txt
    t = re.sub(r"[\U0001F000-\U0001FFFF\u2600-\u27BF]", "", t)
    t = t.replace("“", "").replace("”", "").replace("\"", "")
    t = re.sub(r"\[([^\]]+)\]", r"\1", t)
    for k in sorted(SIGLAS, key=len, reverse=True):
        t = re.sub(r"(?<![\wÀ-ú])" + re.escape(k) + r"(?![\wÀ-ú])", SIGLAS[k], t)
    t = t.replace("a.m.", "ao mês").replace("a.a.", "ao ano").replace("arts.", "artigos").replace("art.", "artigo")
    t = re.sub(r"\bnº\s?", "número ", t)
    t = re.sub(r"\bD\+(\d+)", r"D mais \1", t)
    t = re.sub(r"\bD0\b", "D zero", t)
    t = re.sub(r"\b(\d{1,2})h(\d{2})?\s?[–-]\s?(\d{1,2})h(\d{2})?\b",
               lambda m: "das " + _hora_txt(m.group(1), m.group(2)) + " às " + _hora_txt(m.group(3), m.group(4)), t)
    t = re.sub(r"\b(\d{1,2})h(\d{2})?\b", lambda m: _hora_txt(m.group(1), m.group(2)), t)
    t = re.sub(r"\bmin\b", "minutos", t)
    t = re.sub(r"\b(\d{4,})\.(\d{1,2})\b", lambda m: m.group(1) + " ponto " + m.group(2), t)
    t = re.sub(r"(?<![\wÀ-ú$])([A-Z]{2,3})(?![\wÀ-ú])", lambda m: " ".join(LETRAS[c] for c in m.group(1)), t)
    t = re.sub(r"R\$\s?(" + NUM + r")(\s(?:mil|milhão|milhões|bilhão|bilhões)\b)?", _dinheiro, t)
    t = re.sub(r"(" + NUM + r")\s?%", lambda m: _numero(m.group(1)) + " por cento", t)
    t = re.sub(r"(\d+)\s?([ºª])", _ordinal, t)
    t = re.sub(r"(?<=\d)\s?[–-]\s?(?=\d)", " a ", t)
    t = t.replace("×", " vezes ").replace("÷", " dividido por ").replace("−", " menos ").replace("=", " igual a ")
    t = t.replace("→", ", ").replace("≈", " aproximadamente ").replace("+", " mais ").replace("/", " ou ")
    t = t.replace("·", ",").replace("…", ".").replace("–", ",").replace(" - ", ", ")
    t = t.replace("%", " por cento")
    t = re.sub(NUM, lambda m: _numero(m.group(0)), t)
    t = re.sub(r"\s+([,.:;?!])", r"\1", t)
    t = re.sub(r"([?!:])[.]+", r"\1", t)
    t = re.sub(r"[.]:", ":", t)
    t = re.sub(r",(?=\S)", ", ", t)
    t = re.sub(r"\s+", " ", t).strip()
    if t and t[-1] not in ".!?:;":
        t += "."
    return t


# ---------- gravação ----------
def _abertura(n, titulo, primeira):
    if n is None:
        return f"Oi, aqui é a Sarah, do Grupo Capital dê efe. Este é um treinamento rápido: {falar(titulo)}"
    if primeira:
        return (f"Olá! Eu sou a Sarah, secretária do Grupo Capital dê efe. Vou te acompanhar em toda a trilha de treinamento, "
                f"lendo cada aula com você. Vamos começar pela aula {_n2w(n)}: {falar(titulo)}")
    return f"Oi, aqui é a Sarah, do Grupo Capital dê efe. Esta é a aula {_n2w(n)}: {falar(titulo)}"


def _encerramento(n, total):
    if n is None:
        return "Fim do treinamento. Qualquer dúvida, fale com o seu gestor. Aqui é a Sarah, do Grupo Capital dê efe. Bom trabalho!"
    if n == total:
        return "Você chegou ao fim da trilha. Parabéns pela dedicação! Marque concluí esta aula e combine com o seu gestor a correção da avaliação. Aqui é a Sarah, do Grupo Capital dê efe. Conte comigo."
    return f"Fim da aula {_n2w(n)}. Quando terminar de estudar, marque concluí esta aula, lá no fim da página. Aqui é a Sarah, do Grupo Capital dê efe. Te espero na próxima!"


def gravar(repo, ids=None):
    import numpy as np
    import soundfile as sf
    from kokoro_onnx import Kokoro
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from aulas_1 import AULAS_1
    from aulas_2 import AULAS_2
    from extras import EXTRAS
    aulas = AULAS_1 + AULAS_2
    total = len(aulas)
    aulas = aulas + EXTRAS
    kdir = os.environ.get("KOKORO_DIR", "/tmp/kmodel")
    voz = os.environ.get("SARAH_VOZ", "pf_dora")
    vel = float(os.environ.get("SARAH_VELOCIDADE", "1.0"))
    k = Kokoro(os.path.join(kdir, "kokoro-v1.0.onnx"), os.path.join(kdir, "voices-v1.0.bin"))
    destino = os.path.join(repo, "audio", "sarah")
    os.makedirs(destino, exist_ok=True)
    for i, a in enumerate(aulas):
        if ids and a["id"] not in ids:
            continue
        n = i + 1 if i < total else None
        with open(os.path.join(repo, "aulas", a["slug"] + ".html"), encoding="utf-8") as f:
            soup = BeautifulSoup(f.read(), "html.parser")
        segs = [(int(el["data-seg"]), _texto(el)) for el in soup.select("#conteudo [data-seg]")]
        falas = [("abertura", _abertura(n, a["titulo"], n == 1))]
        falas += [(s, falar(re.sub(r"\s+", " ", t))) for s, t in segs]
        falas.append(("fim", _encerramento(n, total)))
        hash_ = hashlib.sha1(json.dumps([voz, vel, falas], ensure_ascii=False).encode()).hexdigest()
        jpath = os.path.join(destino, a["id"] + ".json")
        mpath = os.path.join(destino, a["id"] + ".mp3")
        if os.path.exists(jpath) and os.path.exists(mpath):
            with open(jpath) as f:
                if json.load(f).get("hash") == hash_:
                    print("sem mudança:", a["id"]); continue
        partes, tempos, pos, sr = [], [], 0.0, 24000
        for seg, txt in falas:
            audio, sr = k.create(txt, voice=voz, speed=vel, lang="pt-br")
            pausa = 0.7 if (seg == "abertura" or (isinstance(seg, int) and soup.select_one(f'[data-seg="{seg}"]').name in ("h2", "h3"))) else 0.4
            if isinstance(seg, int):
                tempos.append([seg, round(pos, 2)])
            partes.append(audio.astype(np.float32))
            partes.append(np.zeros(int(sr * pausa), dtype=np.float32))
            pos += len(audio) / sr + pausa
        with tempfile.TemporaryDirectory() as tmp:
            wav = os.path.join(tmp, "a.wav")
            sf.write(wav, np.concatenate(partes), sr)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", "24000",
                            "-codec:a", "libmp3lame", "-b:a", "48k", mpath], check=True)
        with open(jpath, "w") as f:
            json.dump({"hash": hash_, "voz": voz, "duracao": round(pos, 1), "trechos": tempos}, f)
        print(f"gravada: {a['id']} ({pos/60:.1f} min)", flush=True)


if __name__ == "__main__":
    gravar(sys.argv[1] if len(sys.argv) > 1 else ".", set(sys.argv[2:]) or None)
