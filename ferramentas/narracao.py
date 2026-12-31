"""Narração das aulas com a voz da Sarah.

Dois usos:
  - marcar_segmentos(html): chamado pelo gerar_trilha.py. Marca com data-seg cada trecho
    que a Sarah lê, para o player destacar o trecho na tela durante o áudio.
  - python3 ferramentas/narracao.py <repo> [--qr | --gestores] [id ...]: com --qr, grava o treinamento Método QR
    (metodo-qr/); com --gestores, a capacitação dos gestores (gestores/). Sem opção, grava os MP3 em audio/sarah/<id>.mp3
    e os tempos de cada trecho em audio/sarah/<id>.json. Só regrava a aula cujo texto mudou.
    Precisa de: pip install num2words beautifulsoup4 numpy, ffmpeg e o que voz_sarah.py pede.
Voz: ver voz_sarah.py (português do Brasil). Respiração, pausas e trilha sonora: ver trilha_sonora.py.
O player avisa que a voz é gerada por computador; mantenha o aviso.
"""
import hashlib, json, os, re, subprocess, sys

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
    "BACEN": "Banco Central", "INCC": "i ene cê cê", "INPC": "i ene pê cê", "PPPTA": "pê pê pê tê a", "IPCA": "i pê cê a", "CPF": "cê pê efe", "CNPJ": "cê ene pê jota",
    "PJ": "pê jota", "PF": "pê efe", "DF": "dê efe", "TR": "tê érre", "SFH": "ésse efe agá", "ITBI": "i tê bê i",
    "CET": "cê é tê", "BANT": "Bant", "RH": "érre agá", "WhatsApp": "uatsápi", "Kuota": "Cuota", "Drive": "Dráive",
    "online": "onláine", "role-play": "rôul plei", "Coach Selling": "côuch séling", "lead": "líde", "leads": "lídis",
    "FipeZAP": "Fípe Zápi", "Selic": "Sélic", "IPTU": "i pê tê u",
    "LGPD": "éle gê pê dê", "TJDFT": "tê jota dê efe tê", "raio-X": "raio xis",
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
        if not frac.strip("0"):
            frac = ""  # 70.000,00 se lê "setenta mil"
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
    t = re.sub(r"\b([A-Z])([1-9]\d{0,2})\b", lambda m: LETRAS[m.group(1)] + " " + m.group(2), t)  # célula da planilha: B11
    t = re.sub(r"\b(\d)([A-C])\b", lambda m: m.group(1) + " " + LETRAS[m.group(2)], t)  # cenário 2B
    t = t.replace("a.m.", "ao mês").replace("a.a.", "ao ano").replace("arts.", "artigos").replace("art.", "artigo")
    t = re.sub(r"\bXº mês\b", "mês xis", t)
    t = re.sub(r"\bnº\s?", "número ", t)
    t = re.sub(r"\bRes\.(?=\s)", "Resolução", t)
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
def _abertura(n, titulo, primeira, qr=False, gestores=False, complemento=None):
    if complemento:
        return f"Oi, aqui é a Sarah, do Grupo Capital dê efe. Este é um complemento da aula {_n2w(complemento)}: {falar(titulo)}"
    if gestores:
        if primeira:
            return (f"Olá! Eu sou a Sarah, do Grupo Capital dê efe. Vou te acompanhar na capacitação dos gestores, "
                    f"dez minutos por dia. Dia {_n2w(n)}: {falar(titulo)}")
        return f"Oi, aqui é a Sarah. Dia {_n2w(n)}: {falar(titulo)}"
    if qr:
        if primeira:
            return (f"Olá! Eu sou a Sarah, do Grupo Capital dê efe. Vou te acompanhar no treinamento do Método quê érre no consórcio, "
                    f"lendo cada aula com você. Vamos começar pela aula {_n2w(n)}: {falar(titulo)}")
        return f"Oi, aqui é a Sarah, do Grupo Capital dê efe. Esta é a aula {_n2w(n)} do Método quê érre: {falar(titulo)}"
    if n is None:
        return f"Oi, aqui é a Sarah, do Grupo Capital dê efe. Este é um treinamento rápido: {falar(titulo)}"
    if primeira:
        return (f"Olá! Eu sou a Sarah, secretária do Grupo Capital dê efe. Vou te acompanhar em toda a trilha de treinamento, "
                f"lendo cada aula com você. Vamos começar pela aula {_n2w(n)}: {falar(titulo)}")
    return f"Oi, aqui é a Sarah, do Grupo Capital dê efe. Esta é a aula {_n2w(n)}: {falar(titulo)}"


def _encerramento(n, total, qr=False, gestores=False, complemento=None):
    if complemento:
        return ("Fim do complemento. No rodapé da página você encontra outros materiais. Quando terminar de estudar, marque concluí esta aula. "
                "Aqui é a Sarah, do Grupo Capital dê efe. Te espero na próxima!")
    if gestores:
        if n == total:
            return "Você concluiu a capacitação. Parabéns! Agora leve o seu plano para a direção. Aqui é a Sarah, do Grupo Capital dê efe. Bom trabalho!"
        return "Escreva a sua anotação e marque o dia como concluído. Até a próxima!"
    if qr:
        if n == total:
            return ("Você chegou ao fim do treinamento do Método quê érre. Parabéns! Marque concluí esta aula e combine com o seu gestor "
                    "a correção da avaliação e o role-play final. Aqui é a Sarah, do Grupo Capital dê efe. Bom trabalho!")
        return f"Fim da aula {_n2w(n)}. Quando terminar, marque concluí esta aula, lá no fim da página. Aqui é a Sarah, do Grupo Capital dê efe. Até a próxima!"
    if n is None:
        return "Fim do treinamento. Qualquer dúvida, fale com o seu gestor. Aqui é a Sarah, do Grupo Capital dê efe. Bom trabalho!"
    if n == total:
        return "Você chegou ao fim da trilha. Parabéns pela dedicação! Marque concluí esta aula e combine com o seu gestor a correção da avaliação. Aqui é a Sarah, do Grupo Capital dê efe. Conte comigo."
    return f"Fim da aula {_n2w(n)}. Quando terminar de estudar, marque concluí esta aula, lá no fim da página. Aqui é a Sarah, do Grupo Capital dê efe. Te espero na próxima!"


VERSAO = 6          # aumente para regravar tudo depois de mudar voz, pausas ou mixagem
VELOCIDADE = 1.0
ENTRADA, SAIDA = 2.2, 4.5            # segundos só de música no começo e no fim
PAUSA_FRASE, PAUSA_ITEM, PAUSA_TRECHO, PAUSA_TITULO = 0.4, 0.45, 0.65, 0.85


def _frases(txt):
    """Divide em frases, juntando as muito curtas, que soam melhor lidas com a vizinha."""
    out = []
    for f in re.split(r"(?<=[.!?])\s+(?=[^\W\d_])", txt):
        if out and (len(out[-1]) < 30 or len(f) < 20):
            out[-1] += " " + f
        else:
            out.append(f)
    return out


def gravar(repo, ids=None, qr=False, gestores=False):
    import numpy as np
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from aulas_1 import AULAS_1
    from aulas_2 import AULAS_2
    from extras import EXTRAS
    from complementos import COMPLEMENTOS
    import trilha_sonora as ts
    from voz_sarah import Voz
    aulas = AULAS_1 + AULAS_2
    total = len(aulas)
    numero = {a["id"]: i + 1 for i, a in enumerate(aulas)}  # para dizer de qual aula é o complemento
    aulas = aulas + EXTRAS + COMPLEMENTOS
    pasta_html, destino = os.path.join(repo, "aulas"), os.path.join(repo, "audio", "sarah")
    if qr:  # treinamento à parte: metodo-qr/
        from aulas_metodo_qr import AULAS_QR
        aulas, total = AULAS_QR, len(AULAS_QR)
        pasta_html, destino = os.path.join(repo, "metodo-qr", "aulas"), os.path.join(repo, "metodo-qr", "audio")
    if gestores:  # capacitação dos gestores: gestores/
        from aulas_gestores import AULAS_GESTORES
        aulas, total = AULAS_GESTORES, len(AULAS_GESTORES)
        pasta_html, destino = os.path.join(repo, "gestores", "aulas"), os.path.join(repo, "gestores", "audio")
    voz = "sarah-br"
    vel = float(os.environ.get("SARAH_VELOCIDADE", str(VELOCIDADE)))
    tts = musica = None
    os.makedirs(destino, exist_ok=True)

    def dizer(frase):
        w = tts.dizer(frase, ts.SR)
        alto = np.flatnonzero(np.abs(w) > np.abs(w).max() * 0.006)
        w = w[max(0, alto[0] - int(.07 * ts.SR)):alto[-1] + int(.1 * ts.SR)]
        borda = int(.02 * ts.SR)
        w[:borda] *= np.linspace(0, 1, borda)
        w[-borda:] *= np.linspace(1, 0, borda)
        forte = np.abs(w) > np.abs(w).max() * 0.05
        return w * ts._db(ts.VOZ_DB) / ts._rms(w[forte])

    for i, a in enumerate(aulas):
        if ids and a["id"] not in ids:
            continue
        n = i + 1 if i < total else None
        comp = numero[a["apos"]] if a.get("apos") else None
        with open(os.path.join(pasta_html, a["slug"] + ".html"), encoding="utf-8") as f:
            soup = BeautifulSoup(f.read(), "html.parser")
        els = {int(el["data-seg"]): el for el in soup.select("#conteudo [data-seg]")}
        falas = [("abertura", _abertura(n, a["titulo"], n == 1, qr, gestores, comp))]
        falas += [(s, falar(re.sub(r"\s+", " ", _texto(el)))) for s, el in els.items()]
        falas.append(("fim", _encerramento(n, total, qr, gestores, comp)))
        hash_ = hashlib.sha1(json.dumps([VERSAO, voz, vel, falas], ensure_ascii=False).encode()).hexdigest()
        jpath = os.path.join(destino, a["id"] + ".json")
        mpath = os.path.join(destino, a["id"] + ".mp3")
        if os.path.exists(jpath) and os.path.exists(mpath):
            with open(jpath) as f:
                if json.load(f).get("hash") == hash_:
                    print("sem mudança:", a["id"]); continue
        if tts is None:
            tts, musica = Voz(vel, int(os.environ.get("SARAH_THREADS", "0"))), ts.camadas()
        partes, tempos, falando, pos = [np.zeros(int(ENTRADA * ts.SR))], [], [], int(ENTRADA * ts.SR)
        cresce_de, desde_respiro = 0, 0.0
        for ordem, (seg, txt) in enumerate(falas):
            if isinstance(seg, int):
                tempos.append([seg, round(pos / ts.SR, 2)])
            if ordem == len(falas) - 2:
                cresce_de = pos / ts.SR  # último trecho da aula: a trilha começa a crescer
            nome = els[seg].name if isinstance(seg, int) else "h2"
            pausa = PAUSA_TITULO if nome in ("h2", "h3") else PAUSA_ITEM if nome in ("li", "tr") else PAUSA_TRECHO
            frases = _frases(txt)
            for j, frase in enumerate(frases):
                w = dizer(frase)
                fim = PAUSA_FRASE if j < len(frases) - 1 else pausa
                falando.append((pos / ts.SR, (pos + len(w)) / ts.SR))
                desde_respiro += len(w) / ts.SR
                sil = np.zeros(int(fim * ts.SR))
                if desde_respiro > 7 and not (ordem == len(falas) - 1 and j == len(frases) - 1):
                    r = ts.respiro(min(0.32 + 0.08 * (len(falando) % 3) / 2, fim - 0.12), len(falando)) * ts._db(ts.VOZ_DB - 24)
                    folga = int(.09 * ts.SR)
                    sil[-len(r) - folga:-folga] += r
                    desde_respiro = 0.0
                partes += [w, sil]
                pos += len(w) + len(sil)
        partes.append(np.zeros(int(SAIDA * ts.SR)))
        audio = ts.mixar(np.concatenate(partes), falando, cresce_de, musica)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(ts.SR), "-ac", "1", "-i", "-",
                        "-codec:a", "libmp3lame", "-b:a", "96k", mpath], input=audio.astype(np.float32).tobytes(), check=True)
        with open(jpath, "w") as f:
            json.dump({"hash": hash_, "voz": voz, "duracao": round(len(audio) / ts.SR, 1), "trechos": tempos}, f)
        print(f"gravada: {a['id']} ({len(audio) / ts.SR / 60:.1f} min)", flush=True)


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if x not in ("--qr", "--gestores")]
    gravar(args[0] if args else ".", set(args[1:]) or None, qr="--qr" in sys.argv, gestores="--gestores" in sys.argv)
