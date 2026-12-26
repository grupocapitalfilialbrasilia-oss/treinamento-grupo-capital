"""Gera a capacitação "Gestor do ecossistema" (gestores/index.html, gestores/ferramentas.html e gestores/aulas/*.html).

Treinamento à parte, para os gestores: 25 dias úteis, 10 minutos por dia. Usa o visual de assets/ e a narração
da Sarah (ferramentas/narracao.py, opção --gestores; áudios em gestores/audio/). gestores/gestor.css, gestor.js e
ferramentas.html são editados à mão; este script gera o resto.
Uso: python3 ferramentas/gerar_gestores.py .
"""
import html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narracao import marcar_segmentos
from aulas_gestores import AULAS_GESTORES as AULAS, SEMANAS

REPO = sys.argv[1] if len(sys.argv) > 1 else "."
PASTA = os.path.join(REPO, "gestores")
DIAS = ["segunda", "terça", "quarta", "quinta", "sexta"]
e = html.escape


def pagina_aula(i, a):
    n = i + 1
    ant = AULAS[i - 1] if i else None
    prox = AULAS[i + 1] if i + 1 < len(AULAS) else None
    relembre = ""
    if ant:
        q, r = ant["relembre"]
        relembre = f'<div class="relembre"><h2>Relembre o dia {n - 1}</h2><details><summary>{e(q)}</summary><p>{e(r)}</p></details></div>'
    material = ""
    if a.get("material"):
        rot, href = a["material"]
        material = f'<div data-nao-ler><a class="abrir-material" href="{href}">{e(rot)} →</a></div>'
    fontes = ""
    if a.get("fonte"):
        itens = "".join(f'<li><a href="{h}" target="_blank" rel="noopener">{e(r)}</a></li>' for r, h in a["fonte"])
        fontes = f'<div class="caixa"><h2>Para conferir</h2><ul class="conecta">{itens}</ul></div>'
    nav = '<nav class="navegacao">'
    nav += (f'<a href="{ant["slug"]}.html"><small>← Dia {n - 1}</small>{e(ant["titulo"])}</a>' if ant
            else '<a href="../index.html"><small>←</small>Início da capacitação</a>')
    nav += (f'<a class="prox" href="{prox["slug"]}.html"><small>Dia {n + 1} →</small>{e(prox["titulo"])}</a>' if prox
            else '<a class="prox" href="../index.html"><small>Fim da capacitação →</small>Voltar ao início</a>')
    nav += "</nav>"
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Dia {n}: {e(a['titulo'])} · Gestor do ecossistema</title>
<link rel="stylesheet" href="../../assets/aula.css"><link rel="stylesheet" href="../gestor.css"></head>
<body data-aula="{a['id']}">
<header class="topo"><div class="in"><a href="../index.html">← Gestor do ecossistema</a><span>Dia {n} de {len(AULAS)}</span></div></header>
<main>
<div class="player" data-nao-ler>
<button id="ouvir" class="principal">▶ Ouvir com a Sarah</button>
<button id="parar">⏹ Parar</button>
<select id="velocidade" aria-label="Velocidade"><option value="0.9">0,9×</option><option value="1" selected>1×</option><option value="1.15">1,15×</option><option value="1.25">1,25×</option><option value="1.5">1,5×</option></select>
<span class="estado" id="estado">A Sarah lê a aula com você e marca o trecho na tela. Dois cliques num trecho pulam o áudio para ele. Voz gerada por computador.</span>
<audio id="sarah" preload="none" src="../audio/{a['id']}.mp3"></audio>
</div>
<article id="conteudo">
<div class="etapa" data-nao-ler>Semana {a['semana']}, {DIAS[i % 5]} · {e(SEMANAS[a['semana']][0])}</div>
<h1>{e(a['titulo'])}</h1>
<p class="resumo">{e(a['resumo'])}</p>
{relembre}
{a['html'].strip()}
{material}
<div class="acao"><h2>Faça hoje</h2><p>{e(a['acao'])}</p></div>
</article>
<div class="caixa"><label class="rotulo" for="nota">Minha anotação do dia {n}</label>
<textarea id="nota" rows="4" placeholder="Escreva aqui o que você fez ou descobriu"></textarea>
<p class="ajuda">Fica salva só neste navegador. Não escreva telefone nem CPF de cliente. <a href="../ferramentas.html#caderno">Ver todas as anotações</a></p>
<label class="conclusao"><input type="checkbox" id="concluida"> Concluí o dia {n}</label></div>
{fontes}
{nav}
</main>
<script src="../../assets/aula.js"></script><script src="../gestor.js"></script>
</body></html>
"""


def pagina_indice():
    semanas = ""
    for s, (nome, desc) in SEMANAS.items():
        itens = ""
        for i, a in enumerate(AULAS):
            if a["semana"] != s:
                continue
            tag = '<span class="tag">Prática</span>' if a.get("pratica") else ""
            itens += (f'<a class="aula" data-id="{a["id"]}" href="aulas/{a["slug"]}.html"><span class="n">{i + 1}</span>'
                      f'<span><b>{e(a["titulo"])}</b><span class="r">{e(a["resumo"])}</span></span>{tag}</a>')
        semanas += (f'<section class="semana"><h2>Semana {s}: {e(nome)}</h2><p>{e(desc)}</p><div class="lista">{itens}</div></section>')
    dados = json.dumps([dict(id=a["id"], titulo=a["titulo"], resumo=a["resumo"], href=f"aulas/{a['slug']}.html") for a in AULAS],
                       ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Gestor do ecossistema · Grupo Capital DF</title>
<meta name="claude:search" content="Capacitação imobiliária para gestores de consórcio, em 25 dias úteis de 10 minutos. Mostra a aula do dia, o progresso por semana, um lembrete para a agenda e ferramentas de gestão.">
<link rel="stylesheet" href="../assets/aula.css"><link rel="stylesheet" href="gestor.css"></head>
<body>
<header class="hero"><div class="in">
<h1>Gestor do ecossistema</h1>
<p>A imobiliária a favor do consórcio. Capacitação para os gestores do Grupo Capital DF, com 10 minutos por dia, de segunda a sexta, durante 5 semanas.</p>
</div></header>
<main>
<section class="hoje" aria-live="polite">
<div class="rot" id="hoje-rot">Aula de hoje</div>
<h2 id="hoje-titulo">{e(AULAS[0]['titulo'])}</h2>
<p id="hoje-resumo">{e(AULAS[0]['resumo'])}</p>
<a class="continuar" id="hoje-link" href="aulas/{AULAS[0]['slug']}.html">Começar o dia 1 →</a>
<div class="dias" id="dias" aria-hidden="true"></div>
<div id="frase" class="ajuda">Nenhum dos {len(AULAS)} dias concluído ainda.</div>
</section>
<section class="ritmo"><h2>Como usar os 10 minutos</h2>
<ol class="passos"><li><b>1 minuto</b>Relembre a aula anterior</li><li><b>4 minutos</b>Leia ou ouça com a Sarah</li><li><b>5 minutos</b>Faça a ação do dia</li></ol>
<p>De segunda a quinta há conteúdo novo. Toda sexta é prática com a equipe.</p>
<div class="lembrete"><label for="hora">Lembrete na agenda, às</label><input type="time" id="hora" value="08:15">
<a class="abrir-material sec" id="google" target="_blank" rel="noopener" href="#">Google Agenda</a>
<button class="abrir-material sec" id="ics" type="button">Baixar para outra agenda</button></div></section>
<section class="kit"><h2>Ferramentas do gestor</h2><div class="lista">
<a class="aula" href="ferramentas.html#diagnostico"><span><b>Diagnóstico</b><span class="r">Doze perguntas mostram a porta mais fraca</span></span></a>
<a class="aula" href="ferramentas.html#potencial"><span><b>Calculadora de potencial</b><span class="r">Quantas cotas a base pode gerar</span></span></a>
<a class="aula" href="ferramentas.html#meta"><span><b>Meta de trás para frente</b><span class="r">Da venda até os contatos de cada dia</span></span></a>
<a class="aula" href="ferramentas.html#quadro"><span><b>Quadro do funil</b><span class="r">O que confirmar, prazo e perda por etapa</span></span></a>
<a class="aula" href="ferramentas.html#rituais"><span><b>Pautas prontas</b><span class="r">Mesa de encontros, painel e revisão do mês</span></span></a>
<a class="aula" href="ferramentas.html#plano"><span><b>Plano de 90 dias</b><span class="r">Um foco por mês, para levar à direção</span></span></a>
</div></section>
{semanas}
<p class="dica">O progresso e as anotações ficam salvos neste navegador, então use sempre o mesmo aparelho. Se faltar um dia, continue de onde parou. Os cálculos do consórcio estão na <a href="../index.html">trilha do corretor</a>, e a condução da conversa, no <a href="../metodo-qr/index.html">treinamento Método QR</a>.</p>
</main>
<script>const DIAS = {dados};</script><script src="gestor.js"></script>
</body></html>
"""


for i, a in enumerate(AULAS):
    with open(os.path.join(PASTA, "aulas", a["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(marcar_segmentos(pagina_aula(i, a)))
with open(os.path.join(PASTA, "index.html"), "w", encoding="utf-8") as f:
    f.write(pagina_indice())
print(len(AULAS), "dias gerados em gestores/")
