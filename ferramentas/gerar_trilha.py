"""Gera a trilha de treinamento (index.html e aulas/*.html) no repositório."""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narracao import marcar_segmentos
sys.path.insert(0, os.path.dirname(__file__))
from aulas_1 import AULAS_1
from aulas_2 import AULAS_2
from extras import EXTRAS
from complementos import COMPLEMENTOS
from videos import VIDEOS

REPO = sys.argv[1]
AULAS = AULAS_1 + AULAS_2
# Ordem de estudo: cada complemento entra depois da aula em "apos", sem mudar a numeração das aulas.
SEQUENCIA = []
for _i, _a in enumerate(AULAS):
    SEQUENCIA.append((f"Aula {_i + 1}", _a))
    SEQUENCIA += [(f"Complemento da aula {_i + 1}", c) for c in COMPLEMENTOS if c["apos"] == _a["id"]]
assert len(SEQUENCIA) == len(AULAS) + len(COMPLEMENTOS), "complemento com 'apos' de aula que não existe"
ETAPAS = {
    1: ("Boas-vindas", "Semana 1", "Quem somos, cultura, produtos e o seu plano."),
    2: ("Fundamentos do consórcio", "Semana 1", "Como o consórcio funciona e as regras de cada administradora."),
    3: ("Cálculos na calculadora", "Semana 2", "Parcela, lance, custo da carta e alavancagem, na calculadora comum e na HP 12C."),
    4: ("Método comercial", "Semana 3", "A conversa consultiva, as perguntas do Método QR, a escolha do caminho e as objeções."),
    5: ("Atendimento na prática", "Semana 4", "Rotina, Kuota na prática, cadências, scripts e avaliação final."),
}
# Simuladores que o corretor abre direto da página inicial, sem entrar numa aula.
SIMULADORES = [
    ("Simulador para apresentação", "simulador-apresentacao.html",
     "Para mostrar ao cliente: vender a carta, comprar o imóvel ou ter várias cotas."),
    ("Simulador de alavancagem", "simulador-alavancagem.html",
     "Para estudar e montar a estratégia com várias cotas (aula 8)."),
    ("Alavancagem financeira (site)", "https://grupocapitaldf.com.br/alavancagem",
     "Página do nosso site para mostrar ao cliente: compra à vista ou alavancagem, ano a ano."),
]
e = html.escape


def rodape_videos(a):
    """Vídeos do canal usados na Universidade do Consórcio. Fica fora da narração."""
    lista = VIDEOS.get(a["id"])
    if not lista:
        return ""
    itens = "".join(
        f'<li><a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">{e(titulo)}</a> <small>({minutos} min)</small>'
        + (f'<br><small><b>Na nossa trilha:</b> {e(obs)}</small>' if obs else "") + "</li>"
        for titulo, vid, minutos, obs in lista)
    return ('<div class="caixa" data-nao-ler><h2>Para assistir: vídeos do nosso canal</h2>'
            '<p><small>Os mesmos vídeos da Universidade do Consórcio, no YouTube. Se alguma fala for diferente da aula, vale a aula.</small></p>'
            f'<ul class="conecta">{itens}</ul></div>')


def pagina_aula(pos, a):
    rotulo = SEQUENCIA[pos][0]
    rot_ant, ant = SEQUENCIA[pos - 1] if pos > 0 else (None, None)
    rot_prox, prox = SEQUENCIA[pos + 1] if pos + 1 < len(SEQUENCIA) else (None, None)
    posicao = rotulo if a.get("apos") else f"{rotulo} de {len(AULAS)}"
    etapa_nome = ETAPAS[a["etapa"]][0]
    objetivos = "".join(f"<li>{e(o)}</li>" for o in a["objetivos"])
    audios = ""
    for rot, src in a.get("audio", []):
        audios += f'<div style="width:100%"><small>{e(rot)}</small><audio controls preload="none" src="../{src}"></audio></div>'
    material = ""
    if a.get("material"):
        rot, href = a["material"]
        material = f'<p><a class="abrir-material" href="../{href}">{e(rot)} →</a></p>'
    if a.get("material_extra"):  # fora do áudio, para não mudar a narração já gravada
        rot, href, desc = a["material_extra"]
        material += f'<div class="caixa" data-nao-ler><p>{e(desc)}</p><a class="abrir-material sec" href="../{href}">{e(rot)} →</a></div>'
    fontes = ""
    if a.get("fonte"):
        itens = "".join(f'<li><a href="../{href}" target="_blank" rel="noopener">{e(rot)}</a></li>' for rot, href in a["fonte"])
        fontes = f'<div class="caixa" data-nao-ler><h2>Material original</h2><ul class="conecta">{itens}</ul></div>'
    nav = '<nav class="navegacao" data-nao-ler>'
    nav += (f'<a href="{ant["slug"]}.html"><small>← {rot_ant}</small>{e(ant["titulo"])}</a>' if ant
            else '<a href="../index.html"><small>←</small>Trilha de treinamento</a>')
    nav += (f'<a class="prox" href="{prox["slug"]}.html"><small>{rot_prox} →</small>{e(prox["titulo"])}</a>' if prox
            else '<a class="prox" href="../index.html"><small>Fim da trilha →</small>Voltar à trilha</a>')
    nav += '</nav>'
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{rotulo}: {e(a['titulo'])} · Grupo Capital DF</title>
<link rel="stylesheet" href="../assets/aula.css"></head>
<body data-aula="{a['id']}">
<header class="topo"><div class="in"><a href="../index.html">← Trilha de treinamento</a><span>{posicao}</span></div></header>
<main>
<div class="player" data-nao-ler>
<button id="ouvir" class="principal">▶ Ouvir com a Sarah</button>
<button id="parar">⏹ Parar</button>
<select id="velocidade" aria-label="Velocidade"><option value="0.9">0,9×</option><option value="1" selected>1×</option><option value="1.15">1,15×</option><option value="1.25">1,25×</option><option value="1.5">1,5×</option></select>
<span class="estado" id="estado">A Sarah lê a aula com você e marca o trecho na tela. Dois cliques num trecho pulam o áudio para ele. Voz gerada por computador.</span>
<audio id="sarah" preload="none" src="../audio/sarah/{a['id']}.mp3"></audio>
{audios}
</div>
<article id="conteudo">
<div class="etapa" data-nao-ler>Etapa {a['etapa']} · {e(etapa_nome)}</div>
<h1>{e(a['titulo'])}</h1>
<p class="resumo">{e(a['resumo'])}</p>
<div class="meta" data-nao-ler><span>⏱ {e(a['tempo'])}</span></div>
<div class="caixa objetivos"><h2>Nesta aula você vai</h2><ul>{objetivos}</ul></div>
{material}
{a['html']}
</article>
{fontes}
{rodape_videos(a)}
<div class="caixa" data-nao-ler><label class="conclusao"><input type="checkbox" id="concluida"> Concluí esta aula</label></div>
{nav}
</main>
<script src="../assets/aula.js"></script>
</body></html>
"""


def pagina_indice():
    dados = [dict(id=a["id"], n="+" if a.get("apos") else rotulo.split()[-1], rotulo=rotulo, titulo=a["titulo"], resumo=a["resumo"],
                  tempo=a["tempo"], etapa=a["etapa"], href=f"aulas/{a['slug']}.html") for rotulo, a in SEQUENCIA]
    etapas = [dict(n=k, nome=v[0], semana=v[1], desc=v[2]) for k, v in ETAPAS.items()]
    simuladores = "".join(
        f'<a class="aula" href="{href}"><span class="n">↗</span><span><b>{e(nome)}</b><span class="r">{e(desc)}</span></span></a>'
        for nome, href, desc in SIMULADORES)
    return """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Trilha de treinamento do corretor · Grupo Capital DF</title>
<link rel="stylesheet" href="assets/aula.css">
<style>
 .hero { background:var(--azul); color:#fff; }
 .hero .in { max-width:860px; margin:0 auto; padding:36px 20px 28px; }
 .hero h1 { color:#fff; margin:0 0 6px; }
 .hero p { margin:0; opacity:.9; }
 .prog { background:#fff; border:1px solid var(--borda); border-radius:14px; padding:18px 20px; margin:-22px 0 24px; position:relative; box-shadow:0 6px 20px rgba(30,79,143,.10); }
 .prog .linha { display:flex; justify-content:space-between; align-items:baseline; gap:12px; flex-wrap:wrap; }
 .prog .pct { font-size:28px; font-weight:800; color:var(--azul); }
 .barra { height:10px; background:#e8edf5; border-radius:99px; overflow:hidden; margin:10px 0; }
 .barra span { display:block; height:100%; width:0; background:linear-gradient(90deg,var(--azul),var(--verde)); transition:width .4s; }
 .continuar { display:inline-block; background:var(--verde); color:#fff; font-weight:700; text-decoration:none; padding:10px 16px; border-radius:10px; margin-top:6px; }
 .etp { margin:30px 0 10px; display:flex; gap:14px; align-items:flex-start; }
 .etp .num { flex:none; width:40px; height:40px; border-radius:50%; background:var(--azul); color:#fff; display:flex; align-items:center; justify-content:center; font-weight:800; }
 .etp.ok .num { background:var(--verde); }
 .etp h2 { margin:0; }
 .etp small { color:var(--suave); }
 .lista { display:grid; gap:10px; margin-left:54px; }
 .aula { display:flex; gap:12px; align-items:center; background:#fff; border:1px solid var(--borda); border-radius:12px; padding:12px 14px; text-decoration:none; color:inherit; }
 .aula:hover { border-color:var(--azul); }
 .aula .n { flex:none; width:30px; height:30px; border-radius:8px; background:var(--azul-claro); color:var(--azul); font-weight:700; display:flex; align-items:center; justify-content:center; }
 .aula.feita .n { background:var(--verde); color:#fff; }
 .aula b { display:block; }
 .aula span.r { color:var(--suave); font-size:14px; }
 .aula .t { margin-left:auto; font-size:12px; color:var(--suave); white-space:nowrap; }
 .simuladores h2 { margin:0 0 10px; }
 .simuladores .lista { margin-left:0; }
 .dica { font-size:14px; color:var(--suave); margin-top:30px; }
 @media (max-width:600px) { .lista { margin-left:0; } .aula .t { display:none; } }
</style></head>
<body>
<header class="hero"><div class="in">
<h1>Trilha de treinamento do corretor</h1>
<p>Grupo Capital DF · da integração ao atendimento de excelência, em 5 etapas e 4 semanas. Em toda aula, a Sarah lê o conteúdo com você enquanto o trecho fica marcado na tela.</p>
</div></header>
<main>
<section class="prog" aria-live="polite">
<div class="linha"><strong>Seu progresso</strong><span class="pct" id="pct">0%</span></div>
<div class="barra"><span id="barra"></span></div>
<div id="frase"></div>
<a class="continuar" id="continuar" href="#">Começar a trilha →</a>
</section>
<section class="simuladores"><h2>Simuladores</h2><div class="lista">""" + simuladores + """</div></section>
<div id="trilha"></div>
<p class="dica">Seu progresso fica salvo neste navegador. Marque “Concluí esta aula” no fim de cada aula. Leia na ordem: cada aula usa o que veio antes. Os itens com + são complementos da aula anterior.</p>
</main>
<script>
const AULAS = """ + json.dumps(dados, ensure_ascii=False) + """;
const ETAPAS = """ + json.dumps(etapas, ensure_ascii=False) + """;
const CHAVE = 'gc-treinamentos-feitos';
const feitos = (() => { try { return JSON.parse(localStorage.getItem(CHAVE)) || {}; } catch { return {}; } })();
const trilha = document.getElementById('trilha');
const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
for (const et of ETAPAS) {
  const aulas = AULAS.filter(a => a.etapa === et.n);
  const ok = aulas.every(a => feitos[a.id]);
  const sec = document.createElement('section');
  sec.innerHTML = `<div class="etp ${ok ? 'ok' : ''}"><div class="num">${ok ? '✓' : et.n}</div><div><h2>${esc(et.nome)}</h2><small>${esc(et.semana)} · ${esc(et.desc)}</small></div></div>` +
    '<div class="lista">' + aulas.map(a => `<a class="aula ${feitos[a.id] ? 'feita' : ''}" href="${a.href}"><span class="n">${feitos[a.id] ? '✓' : a.n}</span><span><b>${esc(a.titulo)}</b><span class="r">${a.n === '+' ? esc(a.rotulo) + '. ' : ''}${esc(a.resumo)}</span></span><span class="t">${esc(a.tempo)}</span></a>`).join('') + '</div>';
  trilha.appendChild(sec);
}
const n = AULAS.filter(a => feitos[a.id]).length, total = AULAS.length, pct = Math.round(n / total * 100);
document.getElementById('pct').textContent = pct + '%';
document.getElementById('barra').style.width = pct + '%';
const prox = AULAS.find(a => !feitos[a.id]);
const btn = document.getElementById('continuar');
let frase;
if (n === 0) frase = 'Comece pela aula 1. Cerca de duas horas por dia e em quatro semanas você está pronto para atender.';
else if (n === total) frase = 'Parabéns, você concluiu a trilha! Volte às aulas de cálculo e objeções sempre que precisar.';
else frase = `${n} de ${total} aulas e complementos concluídos. Faltam ${total - n}. Continue de onde parou.`;
document.getElementById('frase').textContent = frase;
if (prox) { btn.href = prox.href; btn.textContent = (n ? 'Continuar: ' : 'Começar: ') + prox.rotulo + ' · ' + prox.titulo + ' →'; }
else { btn.style.display = 'none'; }
</script>
</body></html>
"""


os.makedirs(os.path.join(REPO, "aulas"), exist_ok=True)
for i, (_, a) in enumerate(SEQUENCIA):
    with open(os.path.join(REPO, "aulas", a["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(marcar_segmentos(pagina_aula(i, a)))


def pagina_extra(a):
    h = pagina_aula(0, a)
    h = h.replace(f"<span>Aula 1 de {len(AULAS)}</span>", "<span>Treinamento rápido</span>")
    h = h.replace("<title>Aula 1:", "<title>Treinamento:")
    h = h.replace(f"Etapa {a['etapa']} · {e(ETAPAS[a['etapa']][0])}", "Treinamento rápido")
    ini, fim = h.index('<nav class="navegacao"'), h.index("</nav>") + len("</nav>")
    nav = ('<nav class="navegacao" data-nao-ler><a href="../index.html"><small>←</small>Trilha de treinamento</a>'
           '<a class="prox" href="13-rotina-funil-e-kuota.html"><small>Para revisar →</small>Rotina, funil e Kuota</a></nav>')
    return h[:ini] + nav + h[fim:]


for a in EXTRAS:
    with open(os.path.join(REPO, "aulas", a["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(marcar_segmentos(pagina_extra(a)))
with open(os.path.join(REPO, "index.html"), "w", encoding="utf-8") as f:
    f.write(pagina_indice())
print(len(AULAS), "aulas e", len(COMPLEMENTOS), "complementos gerados")
