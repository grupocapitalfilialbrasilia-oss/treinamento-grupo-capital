"""Gera o treinamento "Método QR no consórcio" (metodo-qr/index.html e metodo-qr/aulas/*.html).

Treinamento à parte da trilha do corretor, com página e endereço próprios. Usa o mesmo visual (assets/)
e a mesma narração da Sarah (ferramentas/narracao.py, opção --qr; áudios em metodo-qr/audio/).
Uso: python3 ferramentas/gerar_metodo_qr.py .
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narracao import marcar_segmentos
from aulas_metodo_qr import AULAS_QR, ETAPAS_QR

REPO = sys.argv[1] if len(sys.argv) > 1 else "."
PASTA = os.path.join(REPO, "metodo-qr")
e = html.escape


def pagina_aula(i, a):
    n = i + 1
    ant = AULAS_QR[i - 1] if i > 0 else None
    prox = AULAS_QR[i + 1] if i + 1 < len(AULAS_QR) else None
    etapa_nome = ETAPAS_QR[a["etapa"]][0]
    objetivos = "".join(f"<li>{e(o)}</li>" for o in a["objetivos"])
    audios = ""
    for rot, src in a.get("audio", []):
        audios += f'<div style="width:100%"><small>{e(rot)}</small><audio controls preload="none" src="../../{src}"></audio></div>'
    material = ""
    if a.get("material"):
        rot, href = a["material"]
        material = f'<p><a class="abrir-material" href="../../{href}">{e(rot)} →</a></p>'
    if a.get("material_extra"):  # fora do áudio, para não mudar a narração já gravada
        rot, href, desc = a["material_extra"]
        material += f'<div class="caixa" data-nao-ler><p>{e(desc)}</p><a class="abrir-material sec" href="../../{href}">{e(rot)} →</a></div>'
    fontes = ""
    if a.get("fonte"):
        itens = "".join(f'<li><a href="../../{href}" target="_blank" rel="noopener">{e(rot)}</a></li>' for rot, href in a["fonte"])
        fontes = f'<div class="caixa" data-nao-ler><h2>Material original</h2><ul class="conecta">{itens}</ul></div>'
    nav = '<nav class="navegacao" data-nao-ler>'
    nav += (f'<a href="{ant["slug"]}.html"><small>← Aula {n-1}</small>{e(ant["titulo"])}</a>' if ant
            else '<a href="../index.html"><small>←</small>Treinamento Método QR</a>')
    nav += (f'<a class="prox" href="{prox["slug"]}.html"><small>Aula {n+1} →</small>{e(prox["titulo"])}</a>' if prox
            else '<a class="prox" href="../index.html"><small>Fim do treinamento →</small>Voltar ao início</a>')
    nav += '</nav>'
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Aula {n}: {e(a['titulo'])} · Método QR · Grupo Capital DF</title>
<link rel="stylesheet" href="../../assets/aula.css"></head>
<body data-aula="{a['id']}">
<header class="topo"><div class="in"><a href="../index.html">← Treinamento Método QR</a><span>Aula {n} de {len(AULAS_QR)}</span></div></header>
<main>
<div class="player" data-nao-ler>
<button id="ouvir" class="principal">▶ Ouvir com a Sarah</button>
<button id="parar">⏹ Parar</button>
<select id="velocidade" aria-label="Velocidade"><option value="0.9">0,9×</option><option value="1" selected>1×</option><option value="1.15">1,15×</option><option value="1.25">1,25×</option><option value="1.5">1,5×</option></select>
<span class="estado" id="estado">A Sarah lê a aula com você e marca o trecho na tela. Dois cliques num trecho pulam o áudio para ele. Voz gerada por computador.</span>
<audio id="sarah" preload="none" src="../audio/{a['id']}.mp3"></audio>
{audios}
</div>
<article id="conteudo">
<div class="etapa" data-nao-ler>Parte {a['etapa']} · {e(etapa_nome)}</div>
<h1>{e(a['titulo'])}</h1>
<p class="resumo">{e(a['resumo'])}</p>
<div class="meta" data-nao-ler><span>⏱ {e(a['tempo'])}</span></div>
<div class="caixa objetivos"><h2>Nesta aula você vai</h2><ul>{objetivos}</ul></div>
{material}
{a['html']}
</article>
{fontes}
<div class="caixa" data-nao-ler><label class="conclusao"><input type="checkbox" id="concluida"> Concluí esta aula</label></div>
{nav}
</main>
<script src="../../assets/aula.js"></script>
</body></html>
"""


def pagina_indice():
    dados = [dict(id=a["id"], n=i + 1, titulo=a["titulo"], resumo=a["resumo"], tempo=a["tempo"],
                  etapa=a["etapa"], href=f"aulas/{a['slug']}.html") for i, a in enumerate(AULAS_QR)]
    etapas = [dict(n=k, nome=v[0], semana=v[1], desc=v[2]) for k, v in ETAPAS_QR.items()]
    return """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Treinamento Método QR · Grupo Capital DF</title>
<link rel="stylesheet" href="../assets/aula.css">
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
<h1>Treinamento Método QR no consórcio</h1>
<p>Grupo Capital DF · treinamento à parte, depois da trilha do corretor. O método da Universidade QR traduzido para a venda de cartas de consórcio, em 9 aulas. Em toda aula, a Sarah lê o conteúdo com você enquanto o trecho fica marcado na tela.</p>
</div></header>
<main>
<section class="prog" aria-live="polite">
<div class="linha"><strong>Seu progresso</strong><span class="pct" id="pct">0%</span></div>
<div class="barra"><span id="barra"></span></div>
<div id="frase"></div>
<a class="continuar" id="continuar" href="#">Começar o treinamento →</a>
</section>
<div id="trilha"></div>
<p class="dica">Seu progresso fica salvo neste navegador. Marque “Concluí esta aula” no fim de cada aula. Leia na ordem: cada aula usa o que veio antes. A <a href="../aulas/10-metodo-qr.html">aula 10 da trilha</a> é a introdução; aqui o método vai a fundo. <a href="../index.html">Abrir a trilha do corretor</a>.</p>
</main>
<script>
const AULAS_QR = """ + json.dumps(dados, ensure_ascii=False) + """;
const ETAPAS_QR = """ + json.dumps(etapas, ensure_ascii=False) + """;
const CHAVE = 'gc-treinamentos-feitos';
const feitos = (() => { try { return JSON.parse(localStorage.getItem(CHAVE)) || {}; } catch { return {}; } })();
const trilha = document.getElementById('trilha');
const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
for (const et of ETAPAS_QR) {
  const aulas = AULAS_QR.filter(a => a.etapa === et.n);
  const ok = aulas.every(a => feitos[a.id]);
  const sec = document.createElement('section');
  sec.innerHTML = `<div class="etp ${ok ? 'ok' : ''}"><div class="num">${ok ? '✓' : et.n}</div><div><h2>${esc(et.nome)}</h2><small>${esc(et.semana)} · ${esc(et.desc)}</small></div></div>` +
    '<div class="lista">' + aulas.map(a => `<a class="aula ${feitos[a.id] ? 'feita' : ''}" href="${a.href}"><span class="n">${feitos[a.id] ? '✓' : a.n}</span><span><b>${esc(a.titulo)}</b><span class="r">${esc(a.resumo)}</span></span><span class="t">${esc(a.tempo)}</span></a>`).join('') + '</div>';
  trilha.appendChild(sec);
}
const n = AULAS_QR.filter(a => feitos[a.id]).length, total = AULAS_QR.length, pct = Math.round(n / total * 100);
document.getElementById('pct').textContent = pct + '%';
document.getElementById('barra').style.width = pct + '%';
const prox = AULAS_QR.find(a => !feitos[a.id]);
const btn = document.getElementById('continuar');
let frase;
if (n === 0) frase = 'Comece pela aula 1. Uma aula por dia, com o role-play em dupla, e em duas semanas o método vira hábito.';
else if (n === total) frase = 'Parabéns, você concluiu o treinamento! Volte às aulas de diagnóstico e objeções sempre que precisar.';
else frase = `${n} de ${total} aulas concluídas. Faltam ${total - n}. Continue de onde parou.`;
document.getElementById('frase').textContent = frase;
if (prox) { btn.href = prox.href; btn.textContent = (n ? 'Continuar: ' : 'Começar: ') + 'Aula ' + prox.n + ' · ' + prox.titulo + ' →'; }
else { btn.style.display = 'none'; }
</script>
</body></html>
"""


os.makedirs(os.path.join(PASTA, "aulas"), exist_ok=True)
for i, a in enumerate(AULAS_QR):
    with open(os.path.join(PASTA, "aulas", a["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(marcar_segmentos(pagina_aula(i, a)))
with open(os.path.join(PASTA, "index.html"), "w", encoding="utf-8") as f:
    f.write(pagina_indice())
print(len(AULAS_QR), "aulas geradas em metodo-qr/")
