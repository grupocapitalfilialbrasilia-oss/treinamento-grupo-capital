"""Aulas "Kuota na prática": as 9 aulas da Academia do Kuota ligadas à nossa operação.

O texto é nosso. O vídeo original fica na Academia, dentro do login do Kuota, e só entra por link.
"""
KUOTA = "https://kuota.com.br"


def links(aula, minutos, tela, rotulo):
    """Botões da lição. Ficam fora da narração da Sarah."""
    return (f'<div data-nao-ler><a class="abrir-material" target="_blank" rel="noopener" href="{KUOTA}/app/academia/{aula}">'
            f'▶ Ver a aula na Academia ({minutos} min)</a>'
            f'<a class="abrir-material sec" target="_blank" rel="noopener" href="{KUOTA}{tela}">{rotulo} →</a></div>')


AULAS_KUOTA = [
dict(
 id="kuota-atender", etapa=5, slug="14-kuota-na-pratica-atender", titulo="Kuota na prática 1: atender sem perder ninguém",
 resumo="Cinco telas para o dia a dia: funil, próxima ação, pausa e perda, conversas do WhatsApp e mensagens prontas.",
 tempo="18 min de Academia + prática",
 objetivos=["Ler o funil e saber quem atender primeiro.",
            "Deixar todo lead com próxima ação, pausado ou perdido com motivo.",
            "Atender pelo WhatsApp do Kuota com dono e com mensagens prontas."],
 html=f"""
<section class="bloco"><h2>Como estudar esta aula</h2>
<p>Na aula 13 você viu a regra: todo lead ativo tem etapa, responsável e próxima atividade. Aqui você vê <b>em qual tela</b> isso acontece.</p>
<ol><li>Leia ou ouça a lição.</li><li>Veja o vídeo na Academia do Kuota, com o seu login aberto.</li><li>Faça a missão na sua própria carteira, na hora.</li></ol></section>

<section class="bloco"><h2>Lição 1 · Funil de leads</h2>
<p>O funil é o quadro da sua carteira. Cada cartão é um cliente e cada coluna é uma etapa. As oito etapas da aula 13 aparecem assim no Kuota:</p>
<table><tr><th>Etapa da trilha</th><th>Coluna no Kuota</th></tr>
<tr><td>1. Lead recebido</td><td>Lead</td></tr>
<tr><td>2. Contato realizado</td><td>Primeiro contato</td></tr>
<tr><td>3. Diagnóstico concluído</td><td>Diagnóstico</td></tr>
<tr><td>4. Reunião agendada</td><td>Reunião</td></tr>
<tr><td>5. Estratégia apresentada e 6. Em decisão</td><td>Proposta</td></tr>
<tr><td>7. Contratação</td><td>Venda</td></tr>
<tr><td>8. Pós-venda</td><td>Funil Pós-venda, no alto da tela</td></tr></table>
<ul><li>Comece pelo quadro <b>O que fazer agora</b>, no alto. Ele mostra quem ainda está sem o primeiro contato.</li>
<li>Arraste o cartão quando o critério da etapa for cumprido, não antes.</li>
<li>Clique no nome para abrir a ficha: conversa, anotações, atividades e dados do cliente.</li></ul>
<p class="regra">Missão: abra o funil e zere a fila de quem está sem primeiro contato, começando pelo mais antigo.</p>
{links("leads", 4, "/app/leads", "Abrir o funil")}</section>

<section class="bloco"><h2>Lição 2 · Próxima ação com prazo</h2>
<p>A cor do cartão mostra quem está ficando para trás:</p>
<table><tr><th>Cor</th><th>O que significa</th><th>O que fazer</th></tr>
<tr><td>Vermelho</td><td>A ação está atrasada</td><td>Faça agora ou remarque com data real</td></tr>
<tr><td>Amarelo</td><td>Não há próxima ação</td><td>Agende uma antes de sair do cartão</td></tr>
<tr><td>Verde</td><td>A ação é para hoje</td><td>Cumpra no bloco certo do seu dia</td></tr></table>
<ul><li>Deixe a lista na ordem <b>Próxima ação primeiro</b>.</li>
<li>Dentro do lead, use Atividade e depois Agendar. Escreva o assunto, não só “ligar”. Exemplo: “Ligar para apresentar o cenário com lance de 30%”.</li>
<li>Ao mudar de etapa, o Kuota sugere o próximo dia útil. Ajuste para o que você combinou com o cliente.</li></ul>
<p class="regra">Missão: na varredura das 12h, não deixe nenhum cartão amarelo ou vermelho.</p>
{links("crm-proxima-acao", 4, "/app/leads", "Abrir o funil")}</section>

<section class="bloco"><h2>Lição 3 · Pausar, perder e reabrir</h2>
<p>Na ficha do lead há o bloco <b>Pausa e perda</b>. Escolher certo mantém o seu funil verdadeiro:</p>
<table><tr><th>O cliente disse</th><th>Use</th><th>O que acontece</th></tr>
<tr><td>“Só consigo ver isso em março.”</td><td>Pausar, com data e motivo</td><td>Sai dos alertas e da cadência, e o sino avisa no dia</td></tr>
<tr><td>“Voltei, vamos conversar.”</td><td>Retomar agora</td><td>Volta ao funil antes da data</td></tr>
<tr><td>“Já fechei com outro.”</td><td>Marcar perda, com o motivo real</td><td>Sai do funil, e o motivo entra no relatório de perdas</td></tr>
<tr><td>Um lead perdido procurou você</td><td>Reabrir lead</td><td>Volta na etapa que você escolher, com o histórico</td></tr></table>
<div class="atencao"><p style="margin:0">Não marque perda só porque o cliente não respondeu hoje. Antes, termine a cadência (aula 16). E nunca use pausa para esconder lead atrasado.</p></div>
<p class="regra">Missão: encontre um cliente que pediu para falar depois e pause com a data que ele deu.</p>
{links("crm-perda-pausa", 4, "/app/leads", "Abrir o funil")}</section>

<section class="bloco"><h2>Lição 4 · Conversas do WhatsApp</h2>
<ul><li>Antes de responder, clique em <b>Assumir</b>. A conversa sai de Livres, passa para Minhas, e nenhum colega responde o mesmo cliente com outra informação.</li>
<li>Use o filtro <b>Esperando resposta</b> para ver quem está aguardando.</li>
<li>Se o cliente mandou áudio, leia a transcrição na própria conversa.</li>
<li>O alto da conversa mostra a etapa e a temperatura. Abra o lead por ali e registre a anotação.</li>
<li>Veja se o assistente automático está ligado naquela conversa. Se você assumiu, combine com o gestor se ele deve ficar desligado.</li></ul>
<p class="regra">Missão: assuma uma conversa livre, responda, registre a anotação e agende a próxima ação.</p>
{links("whatsapp", 4, "/app/whatsapp", "Abrir as conversas")}</section>

<section class="bloco"><h2>Lição 5 · Mensagens prontas</h2>
<p>O Kuota chama de template a mensagem pronta. Ela poupa digitação e evita erro, mas quem personaliza é você.</p>
<ol><li>No campo de mensagem, digite uma barra e escolha o template.</li>
<li>O nome do cliente e o seu nome entram sozinhos.</li>
<li>Antes de enviar, acrescente uma frase sobre o que o cliente contou.</li></ol>
<div class="caixa" data-nao-ler><p>A barra é a tecla <b>/</b>. Ao criar um template, use <code>{{{{nome}}}}</code> para o nome do cliente e <code>{{{{vendedor}}}}</code> para o seu.</p></div>
<div class="atencao"><p style="margin:0">Os templates são da empresa toda. Antes de criar ou mudar um, combine com o gestor. Os textos aprovados estão na aula 16.</p></div>
<p class="regra">Missão: abra os templates, leia os que já existem e escolha qual você usaria depois de uma reunião marcada.</p>
{links("templates", 2, "/app/whatsapp/templates", "Abrir os templates")}</section>

<section class="bloco"><h2>Confira se aprendeu</h2>
<details><summary>O cartão está amarelo. O que falta?</summary><p>A próxima ação. Agende uma atividade com data, hora e assunto.</p></details>
<details><summary>O cliente vai viajar e volta em 20 dias. Pausa ou perda?</summary><p>Pausa, com a data da volta e o motivo. O sino avisa no dia.</p></details>
<details><summary>Por que clicar em Assumir antes de responder?</summary><p>Para a conversa ter dono. Assim dois corretores não respondem o mesmo cliente com informações diferentes.</p></details>
</section>
"""),

dict(
 id="kuota-fechar", etapa=5, slug="15-kuota-na-pratica-fechar", titulo="Kuota na prática 2: simular, contratar e registrar a venda",
 resumo="Quatro telas para a hora de fechar: dois simuladores, a ficha que o cliente preenche e o registro da venda.",
 tempo="20 min de Academia + prática",
 objetivos=["Repetir no simulador as contas que você já faz na calculadora.",
            "Receber dados e documentos do cliente por link, e conferir tudo.",
            "Registrar a venda completa, com você como vendedor."],
 html=f"""
<section class="bloco"><h2>Do número ao contrato</h2>
<p>Esta aula segue a ordem de um fechamento: <b>simular</b>, <b>colher os dados</b> e <b>registrar a venda</b>. Os exercícios usam os mesmos números das aulas 4 e 5. Se o resultado bater, você preencheu certo.</p></section>

<section class="bloco"><h2>Lição 1 · Operação Simples</h2>
<p>Use para responder “quanto fica por mês?” e para mostrar o efeito do lance em uma cota.</p>
<div class="calc"><div class="titulo">Exercício A · a parcela da aula 4</div><ol>
<li>Crédito 200.000, prazo 200, taxa de administração 20 e fundo de reserva 2</li>
<li>Parcela inicial: <span class="res">R$ 1.220</span></li></ol></div>
<div class="calc"><div class="titulo">Exercício B · o lance da aula 4</div><ol>
<li>Mude o crédito para 300.000, com 10% de recursos próprios e 30% de lance embutido</li>
<li>Parcela inicial: <span class="res">R$ 1.830</span></li>
<li>Lance total: <span class="res">R$ 120.000</span></li>
<li>Crédito disponível para comprar: <span class="res">R$ 210.000</span></li></ol></div>
<ul><li>Mostre sempre o crédito disponível, não só o crédito da carta. É com ele que o cliente compra.</li>
<li>Depois do lance, a tela mostra dois caminhos: reduzir a parcela ou reduzir o prazo. Pergunte qual ajuda mais o cliente.</li>
<li>Preencha o reajuste. Com zero, a parcela parece fixa, e ela não é.</li>
<li>O tipo de lance muda a base da conta. Confira a regra no manual das administradoras (aula 3).</li></ul>
<div class="atencao"><p style="margin:0">O campo Expectativa é uma hipótese sua, em meses. Apresente como projeção baseada no histórico do grupo, nunca como data prometida.</p></div>
{links("sim-operacao-simples", 6, "/app/simulador/operacao-simples", "Abrir a Operação Simples")}</section>

<section class="bloco"><h2>Lição 2 · Cota Contemplada</h2>
<p>Use quando o cliente quer uma carta contemplada e pergunta quanto ela custa de verdade.</p>
<div class="calc"><div class="titulo">Exercício C · a carta da aula 5</div><ol>
<li>Carta 100.000, prazo restante 100, entrada 30.000 e parcela média 1.000</li>
<li>Taxa de transferência zero e reajuste zero</li>
<li>Custo total: <span class="res">R$ 30.000</span></li>
<li>Taxa real: <span class="res">42,86%</span>, igual ao passo 4 da aula 5</li></ol></div>
<div class="calc"><div class="titulo">Exercício D · agora com a transferência</div><ol>
<li>Coloque 1.000 na taxa de transferência</li>
<li>Custo total: <span class="res">R$ 31.000</span></li>
<li>Taxa real: <span class="res">44,29%</span></li></ol></div>
<ul><li>Fale da taxa de transferência antes que o cliente pergunte. Isso gera confiança.</li>
<li>Prazo restante é o que falta pagar, não o prazo original do grupo.</li>
<li>Busque a carta real no Estoque de contempladas antes de apresentar.</li></ul>
<div class="atencao"><p style="margin:0">Nesta tela, o custo efetivo mensal do exercício C aparece como 0,36%. Ele dilui o custo total no prazo. Não use esse número para comparar com financiamento. Para isso, use a taxa efetiva da HP 12C, que nessa mesma carta é de 0,76% ao mês (aula 5).</p></div>
{links("sim-cota-contemplada", 5, "/app/simulador/cota-contemplada", "Abrir a Cota Contemplada")}</section>

<section class="bloco"><h2>Lição 3 · Ficha de contratação</h2>
<p>O cliente disse sim. Em vez de pedir documento por documento, mande um link, e ele preenche tudo pelo celular.</p>
<ol><li>Clique em <b>Nova ficha</b> e escolha a venda já registrada ou um cliente novo.</li>
<li>O link já sai copiado. Cole na conversa do cliente e confira o número antes de enviar.</li>
<li>Acompanhe a situação: aguardando, preenchida, expirada ou revogada.</li>
<li>Quando o sino avisar que a ficha foi preenchida, abra e confira tudo.</li></ol>
<p class="fala">“[Nome], para adiantar o seu contrato, preencha esta ficha com os seus dados e a foto do documento. Leva poucos minutos. Assim que chegar, eu confiro e te aviso o próximo passo.”</p>
<div class="atencao"><p style="margin:0">Preenchida não quer dizer conferida. Veja se a foto está legível e se o CPF e o nome batem com o documento. Se o link foi para a pessoa errada, revogue na hora. Não peça senha nem dados de cartão ao cliente.</p></div>
{links("fichas", 4, "/app/fichas", "Abrir as fichas")}</section>

<section class="bloco"><h2>Lição 4 · Registrar a venda</h2>
<p>No lead, use <b>Converter em venda</b>, ou clique em <b>Nova venda</b>. A tela pode estar um pouco diferente do vídeo da Academia: hoje o cadastro fica em uma página só.</p>
<ol><li>Se tiver a CNH, o comprovante ou o extrato da cota, importe. O Kuota preenche os campos e você confere.</li>
<li>Preencha o obrigatório: nome, grupo, cota, data, valor da venda e situação.</li>
<li>Selecione o <b>seu nome</b> no campo Vendedor.</li>
<li>Complete administradora, crédito, prazo e telefone do cliente.</li>
<li>Revise e clique em <b>Registrar venda</b>.</li></ol>
<div class="atencao"><p style="margin:0">O campo Vendedor não é obrigatório, mas venda sem vendedor não gera comissão. Confira antes de registrar. Dúvida sobre a regra de comissão? Fale com o gestor.</p></div>
<p class="regra">Depois de registrar, combine o próximo contato e comece o pós-venda: até 2 dias úteis para explicar canais, contrato e calendário.</p>
{links("vendas", 5, "/app/vendas", "Abrir as vendas")}</section>

<section class="bloco"><h2>Missão final, com o gestor</h2>
<p>Faça os quatro exercícios de simulação e mostre os resultados. Depois, abra a ficha e a tela de venda junto com o gestor e explique cada campo em voz alta, sem salvar. Não crie cliente, ficha ou venda de teste: isso entra nos números da empresa.</p></section>

<section class="bloco"><h2>Confira se aprendeu</h2>
<details><summary>Crédito de R$ 300 mil com 30% de embutido. Quanto o cliente tem para comprar?</summary><p>R$ 210 mil. O embutido sai do próprio crédito.</p></details>
<details><summary>A ficha está como preenchida. Já pode emitir o contrato?</summary><p>Ainda não. Primeiro confira os dados e se os documentos estão legíveis.</p></details>
<details><summary>Qual campo não é obrigatório, mas define a sua comissão?</summary><p>O campo Vendedor.</p></details>
</section>
"""),
]
