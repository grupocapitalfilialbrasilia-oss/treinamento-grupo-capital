# Conteúdo do treinamento "Gestor do ecossistema" (capacitação imobiliária para gestores, em gestores/).
# Base: material próprio do Grupo Capital DF (trilha do corretor, Método QR adaptado, Manual das administradoras)
# e as leis citadas em cada aula. Programas de terceiros serviram só como referência de temas.
# Dias 6 e 21 a 25: o quadro do funil por etapa, a meta de trás para frente e os sinais da base vêm do material aberto
# de Thiago Reis (Growth Machine), reescritos para o consórcio. Ficou de fora o que não serve à nossa base: prospecção
# fria em volume, urgência no fim do mês e números de resultado divulgados pela própria empresa.
# Para mudar uma aula: edite aqui e rode `python3 ferramentas/gerar_gestores.py .` e
# `python3 ferramentas/narracao.py . --gestores` (só regrava o que mudou).
# "relembre" é a pergunta sobre esta aula que aparece no começo da aula seguinte.

SEMANAS = {
    1: ("O negócio imobiliário", "Entender a imobiliária com os olhos de quem vende consórcio."),
    2: ("A base de aluguéis", "Inquilinos e proprietários que já confiam em nós: cotas e indicações."),
    3: ("Os imóveis captados", "Ligar quem tem carta a quem tem imóvel."),
    4: ("Campanhas e construtoras", "Trazer gente nova e levar cada um ao caminho certo."),
    5: ("A gestão do ecossistema", "Funil único, números, rituais e o plano de 90 dias."),
}

L6530 = ("Lei 6.530/1978 (corretagem de imóveis)", "https://www.planalto.gov.br/ccivil_03/leis/L6530.htm")
L8245 = ("Lei 8.245/1991 (Lei do Inquilinato)", "https://www.planalto.gov.br/ccivil_03/leis/L8245.htm")
L4591 = ("Lei 4.591/1964 (incorporações)", "https://www.planalto.gov.br/ccivil_03/leis/L4591.htm")
LGPD = ("Lei 13.709/2018 (LGPD)", "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/L13709.htm")
CDC = ("Lei 8.078/1990 (Código de Defesa do Consumidor)", "https://www.planalto.gov.br/ccivil_03/leis/L8078compilado.htm")
CANVAS = ("Vídeo de referência: Sales Model Canvas, de Thiago Reis", "https://www.youtube.com/watch?v=t7RQ9Y4t5nM")
MANUAL = ("Manual das administradoras", "../../manual-das-administradoras.html")

AULAS_GESTORES = [
# ---------------------------------------------------------------- semana 1
dict(id="ge-01", semana=1, slug="01-o-ecossistema", titulo="O ecossistema da Capital em uma página",
 resumo="Quatro portas de entrada, um centro só: o consórcio.",
 html="""
<section class="bloco"><h2>A ideia central</h2>
<p>O Grupo Capital DF tem consórcio, cartas contempladas e uma imobiliária. Separados, são três negócios que disputam a sua atenção. Juntos, um alimenta o outro, e o consórcio fica no centro.</p>
<div class="grade">
<div><b>Base de aluguéis</b>Inquilinos e proprietários que já nos conhecem. Podem comprar cotas e indicar pessoas.</div>
<div><b>Imóveis captados</b>O destino da carta. O cliente contemplado precisa de um imóvel, e nós podemos ter esse imóvel.</div>
<div><b>Campanhas</b>Gente nova que procura casa, aluguel ou investimento, e ainda não pensou em consórcio.</div>
<div><b>Construtoras</b>Imóveis novos para os nossos clientes, e um caminho a mais de compra para os clientes delas.</div></div></section>
<section class="bloco"><h2>Por que isso favorece o consórcio</h2>
<p>O cliente não acorda querendo uma cota. Ele quer sair do aluguel, comprar o segundo imóvel ou vender bem o que tem. A imobiliária conversa sobre isso todos os dias. O consórcio entra como o meio de realizar.</p>
<p>E o ciclo continua: quem compra com a nossa carta pode alugar o imóvel conosco, vender conosco e indicar alguém.</p>
<p class="regra">Pergunta que guia todo o treinamento: esta conversa imobiliária abre qual porta para o consórcio?</p></section>""",
 acao="Escreva o nome de um cliente de cada porta que você já conhece: um inquilino ou proprietário, um dono de imóvel à venda, um lead de campanha e um contato de construtora. Se faltar algum, essa é a sua porta mais fraca.",
 relembre=("Quais são as quatro portas de entrada do ecossistema?", "Base de aluguéis, imóveis captados, campanhas e construtoras. No centro está o consórcio.")),

dict(id="ge-02", semana=1, slug="02-como-a-imobiliaria-ganha", titulo="Como uma imobiliária funciona e ganha dinheiro",
 resumo="Captação, venda, locação e administração, sem complicação.",
 html="""
<section class="bloco"><h2>Os quatro trabalhos</h2>
<table><tr><th>Trabalho</th><th>O que é</th><th>De onde vem a receita</th></tr>
<tr><td>Captação</td><td>Trazer o imóvel e a autorização do dono</td><td>Não paga sozinha, mas sem ela nada acontece</td></tr>
<tr><td>Venda</td><td>Aproximar comprador e vendedor até a escritura</td><td>Comissão, em geral uma vez por negócio</td></tr>
<tr><td>Locação</td><td>Encontrar o inquilino e fazer o contrato</td><td>Honorário no início do contrato</td></tr>
<tr><td>Administração</td><td>Cobrar, repassar, vistoriar e resolver</td><td>Percentual todo mês, enquanto durar o contrato</td></tr></table></section>
<section class="bloco"><h2>O que o gestor de consórcio precisa enxergar</h2>
<ul><li><b>A venda dá picos.</b> A administração dá constância e, principalmente, contato mensal com duas famílias por imóvel.</li>
<li><b>A captação é o estoque.</b> Assim como a carta contemplada no Kuota, imóvel sem informação correta não vende.</li>
<li><b>O tempo é diferente.</b> A venda de um imóvel depende de documento, visita e negociação. Não cobre dela o ritmo de uma ligação.</li></ul>
<p>Percentuais de comissão e de administração variam com o contrato e seguem a referência do Creci. Antes de falar de valor, confirme com o responsável pela imobiliária.</p></section>""",
 acao="Pergunte ao responsável pela imobiliária três números de hoje: quantos contratos de aluguel administramos, quantos imóveis temos para vender e quantas vendas saíram nos últimos 90 dias. Anote com a data.",
 relembre=("Qual dos quatro trabalhos da imobiliária gera contato todo mês, e por que isso interessa ao consórcio?", "A administração. Ela mantém relação constante com o inquilino e com o proprietário, que podem comprar cotas e indicar.")),

dict(id="ge-03", semana=1, slug="03-quem-pode-fazer-o-que", titulo="Quem pode fazer o quê",
 resumo="Creci, venda casada e a passagem de bastão entre as equipes.",
 html="""
<section class="bloco"><h2>Intermediar imóvel é atividade regulamentada</h2>
<p>Intermediar compra, venda, permuta e locação de imóveis cabe ao corretor inscrito no Creci e à empresa inscrita. O consultor de consórcio que não tem Creci identifica a oportunidade e passa adiante. Ele não faz visita como corretor, não negocia preço e não promete condição do imóvel.</p>
<table><tr><th>Situação</th><th>Consultor de consórcio</th><th>Corretor com Creci</th></tr>
<tr><td>Cliente quer uma carta</td><td>O consultor conduz a conversa inteira</td><td>O corretor indica o cliente ao consultor</td></tr>
<tr><td>Cliente quer ver um imóvel</td><td>O consultor registra o interesse e passa</td><td>O corretor visita, negocia e conduz</td></tr>
<tr><td>Dono quer vender ou alugar</td><td>O consultor anota o contato e passa</td><td>O corretor avalia, capta e anuncia</td></tr></table></section>
<section class="bloco"><h2>Três limites que o gestor protege</h2>
<ul><li><b>Sem venda casada.</b> Ninguém precisa comprar cota para alugar, renovar ou anunciar um imóvel. O Código de Defesa do Consumidor proíbe esse condicionamento.</li>
<li><b>Autorização por escrito.</b> Só se anuncia imóvel que o dono autorizou por documento, e o anúncio leva o número do Creci.</li>
<li><b>Papel claro.</b> O cliente sabe com quem está falando e o que cada empresa do grupo faz.</li></ul>
<p class="regra">Passagem de bastão boa tem nome do cliente, o que ele quer, o que já foi dito e quem liga, até que horas.</p></section>""",
 acao="Liste quem da sua equipe tem Creci ativo. Ao lado de cada pessoa sem Creci, escreva para quem ela passa um cliente que quer ver imóvel.",
 relembre=("Um inquilino quer renovar o aluguel. Podemos pedir que ele compre uma cota para renovar?", "Não. Isso é venda casada. A cota é uma oferta à parte, que ele aceita ou recusa sem nenhum efeito no aluguel."),
 fonte=[L6530, CDC]),

dict(id="ge-04", semana=1, slug="04-o-imovel-que-a-carta-compra", titulo="O imóvel que a carta consegue comprar",
 resumo="Documento, avaliação e garantia: os três filtros antes de animar o cliente.",
 html="""
<section class="bloco"><h2>Contemplado não é o mesmo que pronto para comprar</h2>
<p>Depois da contemplação, a administradora analisa o cliente e o imóvel. O dinheiro vai para o vendedor, e em regra o imóvel fica alienado como garantia até o fim das parcelas. Um imóvel bonito com documento ruim trava a compra.</p></section>
<section class="bloco"><h2>Os três filtros</h2>
<div class="grade">
<div><b>Documento</b>Matrícula atualizada, vendedor que é o dono de verdade, construção averbada e sem pendência que impeça a venda.</div>
<div><b>Avaliação</b>A administradora considera a avaliação dela. Se o preço pedido for maior, a diferença sai do bolso do comprador.</div>
<div><b>Garantia</b>Alguns imóveis, como o rural e o na planta, podem exigir outro imóvel do cliente em garantia.</div></div>
<p>Exemplo: preço de R$ 400.000 e avaliação de R$ 380.000. A carta considera R$ 380.000, e os R$ 20.000 restantes são do comprador.</p></section>
<section class="bloco"><h2>Os custos que aparecem no fim</h2>
<ul><li><b>ITBI.</b> No Distrito Federal, 1% na primeira transmissão de imóvel novo edificado e 2% nos demais casos, pela lei em vigor desde janeiro de 2025. Confirme a alíquota no dia da compra.</li>
<li><b>Cartório e avaliação.</b> Variam com o valor e com a administradora.</li></ul>
<p>Em várias administradoras, até 10% do crédito pode cobrir despesas da compra. A regra de cada uma está no Manual das administradoras.</p></section>""",
 acao="Escolha um imóvel nosso que esteja à venda e passe pelos três filtros. Anote o que falta confirmar: matrícula, averbação, avaliação ou garantia.",
 relembre=("O imóvel custa R$ 400 mil e foi avaliado em R$ 380 mil. Quem paga a diferença?", "O comprador, com recurso próprio. A carta considera o menor valor, que aqui é a avaliação."),
 fonte=[MANUAL]),

dict(id="ge-05", semana=1, slug="05-pratica-diagnostico", titulo="Prática: o raio-X da sua operação", pratica=True,
 resumo="Doze perguntas mostram qual porta está mais fraca hoje.",
 html="""
<section class="bloco"><h2>Dia de prática</h2>
<p>Na sexta não há matéria nova. É o dia de usar o que você estudou na sua equipe.</p>
<ol><li>Abra o diagnóstico e responda às doze perguntas com sinceridade. Leva três minutos.</li>
<li>Veja qual das quatro portas ficou com a menor nota.</li>
<li>Escolha <b>um</b> ponto dessa porta para melhorar nas próximas semanas. Só um.</li>
<li>Conte para a equipe, na reunião de abertura de segunda, qual foi o ponto escolhido e por quê.</li></ol></section>
<section class="bloco"><h2>Como ler o resultado</h2>
<p>Nota baixa não é bronca. É o lugar onde um esforço pequeno rende mais. Quase sempre a primeira melhora vem de organizar quem já está dentro de casa, e não de comprar mais leads.</p>
<p class="regra">Guarde a nota de hoje. Você vai repetir o diagnóstico no dia 25 e comparar.</p></section>""",
 material=("Abrir o diagnóstico", "../ferramentas.html#diagnostico"),
 acao="Escreva a porta mais fraca, o ponto que você vai melhorar e o nome de quem vai ajudar.",
 relembre=("Por que começar pela porta mais fraca, e só com um ponto?", "Porque ali um esforço pequeno rende mais, e um foco por vez é o que a equipe consegue cumprir.")),

# ---------------------------------------------------------------- semana 2
dict(id="ge-06", semana=2, slug="06-dois-clientes-por-contrato", titulo="Cada contrato de aluguel tem dois clientes",
 resumo="O inquilino quer sair do aluguel. O proprietário quer aumentar a renda.",
 html="""
<section class="bloco"><h2>Uma base que já confia em nós</h2>
<p>Em uma campanha, você paga para falar com quem não te conhece. Na base de aluguéis, a pessoa já assinou contrato, já ligou para resolver um problema e sabe onde fica o escritório. A conversa começa muito à frente.</p>
<table><tr><th>Cliente</th><th>O que ele quer</th><th>O que o incomoda</th><th>Porta para o consórcio</th></tr>
<tr><td>Inquilino</td><td>Quer ter o próprio imóvel</td><td>Sente o reajuste e a mudança</td><td>Pode planejar a primeira casa</td></tr>
<tr><td>Proprietário</td><td>Quer renda, segurança e patrimônio</td><td>Teme o mês vazio e a manutenção</td><td>Pode planejar o próximo imóvel de renda</td></tr></table></section>
<section class="bloco"><h2>Os sinais de que chegou a hora</h2>
<ul><li><b>Reajuste do aluguel.</b> O inquilino faz contas nesse mês.</li>
<li><b>Contrato perto do fim.</b> Ele vai decidir se fica, muda ou compra.</li>
<li><b>Família crescendo ou mudança de emprego.</b> O imóvel atual deixou de servir.</li>
<li><b>Proprietário que recebeu bem o ano todo.</b> Está satisfeito e pode querer repetir.</li>
<li><b>Proprietário cansado.</b> Pode querer vender, e isso é uma captação.</li></ul>
<p>Sinal tem validade. Fale nas primeiras semanas, enquanto o assunto está na cabeça do cliente. Quem mostra dois sinais ao mesmo tempo vai para o começo da fila.</p>
<p class="regra">Quem está com um problema aberto conosco não recebe oferta. Primeiro resolva. Oferta em cima de reclamação queima a base.</p></section>""",
 acao="Peça ao setor de locação a lista dos contratos que vencem ou reajustam nos próximos 60 dias. Só a quantidade já basta por hoje.",
 relembre=("Quais sinais mostram que um inquilino pode estar pronto para conversar?", "O mês do reajuste e o contrato perto do fim. Também valem família crescendo e mudança de emprego. Dois sinais juntos têm prioridade.")),

dict(id="ge-07", semana=2, slug="07-inquilino-a-conta-honesta", titulo="Inquilino: a conta honesta do aluguel e da parcela",
 resumo="Enquanto a carta não sai, ele paga as duas coisas. Diga isso primeiro.",
 html="""
<section class="bloco"><h2>O erro que derruba a confiança</h2>
<p>A frase “troque o aluguel pela parcela” é bonita e incompleta. Até a contemplação e a compra, o inquilino paga o aluguel <b>e</b> a parcela. Quem descobre isso depois de assinar cancela, reclama e deixa de indicar.</p></section>
<section class="bloco"><h2>A conta na frente do cliente</h2>
<div class="calc"><div class="titulo">Exemplo: crédito de R$ 200.000, 200 meses, taxa de 20% e fundo de reserva de 2%</div><ol>
<li>Parcela inicial: 200.000 × 1,22 ÷ 200 = <span class="res">R$ 1.220</span></li>
<li>Aluguel atual: R$ 1.800</li>
<li>Enquanto espera: 1.800 + 1.220 = <span class="res">R$ 3.020 por mês</span></li>
<li>Depois de comprar e mudar: sai o aluguel, fica a parcela, que é reajustada todo ano</li></ol></div>
<p>Se os R$ 3.020 não cabem, há três ajustes honestos: um crédito menor, uma parcela reduzida até a contemplação, quando o plano permite, ou esperar e guardar para um lance.</p></section>
<section class="bloco"><h2>A abordagem</h2>
<p class="fala">“[Nome], seu contrato completa um ano em março. Muita gente aproveita essa época para pensar se quer continuar no aluguel. Você já fez as contas de quanto precisaria para ter o seu?”</p>
<p>Se ele disser que sim, marque a ligação de análise. Se disser que não quer, agradeça e siga cuidando bem do contrato.</p>
<p class="regra">Prazo de contemplação é sempre projeção, com base no histórico do grupo. Nunca é data marcada.</p></section>""",
 acao="Faça a conta acima com um aluguel real da base e um crédito que compre um imóvel parecido. Veja quanto a família precisaria pagar enquanto espera.",
 relembre=("O que o inquilino paga entre a adesão e a compra do imóvel?", "O aluguel e a parcela, juntos. A soma precisa caber no orçamento antes de assinar.")),

dict(id="ge-08", semana=2, slug="08-proprietario-o-proximo-imovel", titulo="Proprietário: do primeiro ao próximo imóvel",
 resumo="A renda do imóvel atual ajuda a planejar o seguinte, com reserva para o mês vazio.",
 html="""
<section class="bloco"><h2>Um cliente que já entende de patrimônio</h2>
<p>O proprietário já sabe o que é receber aluguel. Você não precisa vender a ideia de investir em imóvel. Precisa mostrar um jeito planejado de chegar ao próximo.</p></section>
<section class="bloco"><h2>A conta com o mês bom e o mês ruim</h2>
<div class="calc"><div class="titulo">Imóvel atual: aluguel de R$ 2.000 e custos de R$ 400. Parcela do novo plano: R$ 1.220</div><ol>
<li>Renda líquida: 2.000 − 400 = <span class="res">R$ 1.600</span></li>
<li>Mês alugado: 1.600 − 1.220 = <span class="res">sobram R$ 380</span></li>
<li>Mês vazio: 400 + 1.220 = <span class="res">saem R$ 1.620 do bolso</span></li>
<li>Reserva para três meses vazios: 3 × 1.620 = <span class="res">R$ 4.860</span></li></ol></div>
<p>Mostrar o mês ruim não atrapalha a venda. Mostra que você cuida do patrimônio dele.</p></section>
<section class="bloco"><h2>Três conversas possíveis</h2>
<ul><li><b>Quer mais renda.</b> Planeje uma cota para o próximo imóvel. Depois da compra, nós podemos administrar os dois.</li>
<li><b>Quer reformar.</b> Há consórcio para construção e reforma, com regras próprias em cada administradora.</li>
<li><b>Quer vender.</b> Passe para o corretor. É uma captação, e o dinheiro da venda pode virar lance ou entrada de um plano novo.</li></ul>
<p class="fala">“[Nome], seu imóvel ficou alugado o ano inteiro. Você pensa em parar nesse ou gostaria de ter o segundo?”</p></section>""",
 acao="Escolha três proprietários com imóvel alugado e sem reclamação aberta. Ao lado de cada nome, escreva qual das três conversas combina mais.",
 relembre=("Por que mostrar o mês vazio ao proprietário?", "Porque a parcela continua mesmo sem aluguel. Com a reserva calculada, ele decide com segurança e confia mais em nós.")),

dict(id="ge-09", semana=2, slug="09-indicacao", titulo="Indicação: o pedido certo na hora certa",
 resumo="Indicação não cai do céu. Tem momento, frase e registro.",
 html="""
<section class="bloco"><h2>Os momentos de ouro</h2>
<ul><li><b>Entrega das chaves.</b> O inquilino está feliz e contando para todo mundo.</li>
<li><b>Problema resolvido.</b> Um conserto rápido vale mais que qualquer propaganda.</li>
<li><b>Repasse em dia.</b> O proprietário percebe que pode confiar.</li>
<li><b>Contemplação ou assinatura.</b> O cliente vive a conquista e conhece alguém com o mesmo sonho.</li></ul></section>
<section class="bloco"><h2>Peça com um rosto em mente</h2>
<p>“Se souber de alguém, me avisa” não funciona, porque ninguém lembra de alguém. Descreva a pessoa:</p>
<p class="fala">“[Nome], que bom que deu certo. Você conhece alguém da família ou do trabalho que também paga aluguel e fala em comprar? Se fizer sentido, pergunte se eu posso ligar e me passe o nome e o telefone.”</p>
<p>Repare no cuidado: quem indica <b>pergunta antes</b> se pode passar o telefone. O indicado atende melhor, e nós respeitamos os dados dele.</p></section>
<section class="bloco"><h2>O retorno que ninguém dá</h2>
<ol><li>Ligue para o indicado no mesmo dia e diga quem indicou.</li>
<li>Registre no Kuota quem indicou, na anotação do lead.</li>
<li>Conte para quem indicou que você já falou com a pessoa. Não revele detalhes da conversa.</li></ol>
<p class="atencao">Prêmio ou desconto por indicação só existe se a direção aprovou a regra por escrito. Ninguém da equipe inventa bônus na conversa.</p></section>""",
 acao="Peça uma indicação hoje a um cliente satisfeito, usando a frase da aula. Anote o que ele respondeu.",
 relembre=("O que muda quando descrevemos a pessoa na hora de pedir indicação?", "O cliente lembra de alguém real. “Alguém que paga aluguel e fala em comprar” traz um rosto; “se souber de alguém” não traz."),
 fonte=[LGPD]),

dict(id="ge-10", semana=2, slug="10-pratica-lista-de-20", titulo="Prática: a primeira lista de 20", pratica=True,
 resumo="Vinte contatos da base, escolhidos com critério e abordados com respeito.",
 html="""
<section class="bloco"><h2>Antes da lista, os dados</h2>
<p>O telefone do inquilino foi entregue para cuidar do aluguel. Usar esse dado para oferecer consórcio precisa de uma base na Lei Geral de Proteção de Dados, a LGPD. Antes do primeiro contato, confirme com a direção:</p>
<ul><li>O que o contrato e o aviso de privacidade dizem sobre ofertas do grupo.</li>
<li>Qual é a base legal escolhida, com a orientação de quem cuida do jurídico.</li>
<li>Como a pessoa pede para não receber mais ofertas, e quem registra esse pedido.</li></ul>
<p class="regra">Pediu para parar, parou. Marcamos no cadastro, e o atendimento do aluguel segue igual.</p></section>
<section class="bloco"><h2>Como montar a lista</h2>
<ol><li>Separe 10 inquilinos com contrato em dia, com reajuste ou vencimento nos próximos 60 dias.</li>
<li>Separe 10 proprietários com imóvel alugado e sem reclamação aberta.</li>
<li>Tire quem já é atendido por um consultor. Esse cliente tem dono.</li>
<li>Divida os nomes na equipe: no máximo cinco por pessoa, com prazo de uma semana.</li>
<li>Combine o objetivo da ligação: marcar a análise. Não é vender cota no telefone.</li></ol></section>
<section class="bloco"><h2>Depois da semana</h2>
<p>Conte quantos atenderam, quantos conversaram e quantos marcaram. Esses três números valem mais que qualquer meta copiada de outra empresa, porque são os nossos.</p></section>""",
 acao="Monte a lista de 20 e escreva quem confirma a parte da LGPD. Sem essa confirmação, a lista fica pronta e ninguém liga.",
 relembre=("O que precisa estar confirmado antes de ligar para a base de aluguéis com oferta de consórcio?", "A base legal na LGPD, o que o aviso de privacidade diz e como registrar quem não quer receber ofertas."),
 fonte=[LGPD]),

# ---------------------------------------------------------------- semana 3
dict(id="ge-11", semana=3, slug="11-captacao-que-vende", titulo="Captação que vende",
 resumo="Dono que quer vender, preço que o mercado aceita e papel em ordem.",
 html="""
<section class="bloco"><h2>Captar não é juntar anúncio</h2>
<p>Cem imóveis com preço errado dão trabalho e não dão venda. O gestor olha a qualidade antes da quantidade. Uma boa captação tem três pernas:</p>
<div class="grade">
<div><b>Motivo</b>O dono sabe por que quer vender e até quando. Quem “só quer ver quanto dá” não está pronto.</div>
<div><b>Preço</b>Definido por comparação com imóveis parecidos na mesma região, e não pelo quanto o dono precisa.</div>
<div><b>Documento</b>Matrícula recente, autorização assinada e pendências conhecidas desde o início.</div></div></section>
<section class="bloco"><h2>A quarta perna, que é só nossa</h2>
<p>Pergunte sempre: <b>este imóvel pode ser comprado com carta de crédito, e o dono aceita receber assim?</b> A resposta separa os imóveis que alimentam o consórcio dos demais.</p>
<p>Marque no cadastro: aceita carta, sim ou não; administradoras compatíveis; e o que falta no documento.</p></section>
<section class="bloco"><h2>Exclusividade</h2>
<p>Com exclusividade, uma só imobiliária trabalha o imóvel por um prazo combinado. Ela pode investir em foto e anúncio, e o dono tem um responsável. Para pedir exclusividade, ofereça um plano: o que será feito em cada semana e quando ele recebe notícias.</p>
<p class="fala">“O senhor vai receber de mim, toda sexta, quantas pessoas viram, quantas visitaram e o que disseram. Se em 30 dias não houver visita, revemos o preço juntos.”</p></section>""",
 acao="Pegue cinco imóveis do nosso estoque e responda para cada um: tem motivo, preço comparado, documento e dono que aceita carta? Conte quantos passam nas quatro.",
 relembre=("Qual pergunta de captação é a que mais ajuda o consórcio?", "Se o imóvel pode ser comprado com carta de crédito e se o dono aceita receber assim."),
 fonte=[L6530]),

dict(id="ge-12", semana=3, slug="12-carta-encontra-imovel", titulo="Carta procura imóvel, imóvel procura carta",
 resumo="Cruzar as duas listas toda semana é o motor do ecossistema.",
 html="""
<section class="bloco"><h2>Dois estoques que precisam conversar</h2>
<p>De um lado, clientes com crédito para usar e cartas contempladas no estoque do Kuota. Do outro, imóveis captados. Quando cada equipe olha só a sua lista, o cliente contemplado compra com outra imobiliária.</p>
<table><tr><th>Quem temos</th><th>O que falta</th><th>O que fazer</th></tr>
<tr><td>Cliente contemplado, sem imóvel</td><td>O imóvel certo</td><td>Corretor busca nos captados e, se não houver, sai para captar sob medida</td></tr>
<tr><td>Cliente quer um imóvel, sem crédito</td><td>A carta certa</td><td>Consultor busca no estoque de contempladas ou estuda um plano</td></tr>
<tr><td>Dono vendendo para comprar outro</td><td>Comprador e plano</td><td>Corretor vende, consultor planeja a próxima compra</td></tr>
<tr><td>Cliente de base ainda não contemplado</td><td>Clareza do objetivo</td><td>Consultor anota região, tipo e valor para o dia da contemplação</td></tr></table></section>
<section class="bloco"><h2>Compare com o crédito certo</h2>
<p>Use sempre o <b>crédito disponível para compra</b>, e não o valor da carta. Uma cota de R$ 300.000 com 30% de lance embutido compra R$ 210.000. Procurar imóvel de R$ 300.000 para esse cliente é perder a visita.</p>
<p>Quando falta pouco, há caminhos: FGTS, recurso próprio ou juntar cartas. Na proposta de carta contemplada do grupo, a junção é só entre cartas da mesma administradora.</p>
<p class="regra">Para o cliente vai uma proposta de carta por vez, com os valores confirmados e a carta ainda disponível.</p></section>""",
 acao="Escolha dois clientes contemplados que ainda não compraram. Escreva região, tipo de imóvel e crédito disponível de cada um, e passe para o corretor hoje.",
 relembre=("Cota de R$ 300 mil com 30% de lance embutido: qual imóvel procurar?", "Um imóvel de até R$ 210 mil, mais o que o cliente tiver de recurso próprio ou FGTS."),
 ),

dict(id="ge-13", semana=3, slug="13-explicar-ao-vendedor", titulo="Como explicar a carta para quem vende o imóvel",
 resumo="O vendedor tem medo de esperar e de não receber. Responda antes que ele pergunte.",
 html="""
<section class="bloco"><h2>O medo do vendedor</h2>
<p>Muito dono recusa consórcio porque imagina que vai entregar a casa e receber em prestações. Não é assim. A administradora paga o vendedor depois de aprovar o cliente, o imóvel e a garantia.</p>
<p class="fala">“O senhor não recebe parcelado. A administradora analisa o comprador e o imóvel, formaliza a garantia e paga ao senhor o valor do crédito. As parcelas são um assunto entre o comprador e ela.”</p></section>
<section class="bloco"><h2>O caminho até o dinheiro</h2>
<ol><li><b>Proposta aceita</b> e contrato que explica o pagamento por consórcio e o prazo.</li>
<li><b>Análise do comprador.</b> Contemplado também passa por análise.</li>
<li><b>Avaliação do imóvel</b> e conferência dos documentos.</li>
<li><b>Contrato, ITBI e registro</b> da garantia na matrícula.</li>
<li><b>Pagamento ao vendedor.</b></li></ol></section>
<section class="bloco"><h2>Prazos que o Manual registra</h2>
<table><tr><th>Administradora</th><th>Referência de prazo</th></tr>
<tr><td>Bradesco</td><td>Pagamento em até 72h depois da análise dos documentos</td></tr>
<tr><td>Itaú</td><td>Processo de 20 a 30 dias em média, e de 30 a 45 com FGTS</td></tr>
<tr><td>Caixa</td><td>Pagamento ao vendedor em até 5 dias úteis; até 90 dias para concluir o uso do crédito aprovado</td></tr>
<tr><td>Santander</td><td>Pagamento em até 7 dias úteis depois do título registrado e da garantia comprovada</td></tr></table>
<p>Esses prazos contam a partir de etapas diferentes, por isso não servem para dizer qual é a mais rápida. O que mais atrasa é documento incompleto. Combine a entrega das chaves depois do pagamento.</p></section>""",
 acao="Treine em voz alta, em um minuto, a explicação para o vendedor. Depois peça que um corretor faça o papel do dono desconfiado.",
 relembre=("O vendedor pergunta se vai receber em parcelas. O que você responde?", "Não. A administradora paga o valor do crédito a ele depois de aprovar comprador, imóvel e garantia. As parcelas são do comprador."),
 fonte=[MANUAL]),

dict(id="ge-14", semana=3, slug="14-imovel-alugado-a-venda", titulo="Imóvel alugado à venda: o primeiro comprador já mora lá",
 resumo="O inquilino tem preferência por lei. Para nós, isso também é oportunidade.",
 html="""
<section class="bloco"><h2>A regra que o gestor precisa saber</h2>
<p>Quando o dono decide vender um imóvel alugado, o inquilino tem preferência para comprar, nas mesmas condições oferecidas a outra pessoa. Está na Lei do Inquilinato.</p>
<ul><li>O dono comunica por escrito o preço, a forma de pagamento, os ônus do imóvel e onde ver os documentos.</li>
<li>O inquilino tem <b>30 dias</b> para aceitar a proposta inteira. Se não aceitar no prazo, perde a preferência naquela oferta.</li>
<li>Se a venda atropelar esse direito, o inquilino pode pedir indenização. Em certos casos, com o contrato averbado na matrícula, pode até ficar com o imóvel.</li>
<li>Há exceções, como doação, permuta e venda judicial.</li></ul>
<p>Mudou o preço ou a condição? A comunicação precisa ser refeita. A imobiliária cuida desse documento com apoio jurídico.</p></section>
<section class="bloco"><h2>Onde o consórcio entra</h2>
<p>O inquilino conhece a casa, o bairro e os vizinhos. Muitas vezes só não compra porque nunca viu um caminho. Por isso a conversa sobre compra começa <b>antes</b> da notificação, já que 30 dias é pouco para começar do zero.</p>
<table><tr><th>Situação do inquilino</th><th>Caminho a estudar</th></tr>
<tr><td>Tem entrada e pressa</td><td>Carta contemplada, se o vendedor aceitar o prazo de análise</td></tr>
<tr><td>Já tem cota contemplada</td><td>Usar o crédito nesse imóvel</td></tr>
<tr><td>Não tem entrada</td><td>Este imóvel talvez não dê, mas o plano para o próximo começa agora</td></tr></table>
<p class="atencao">Nunca use a venda para assustar o inquilino. Ele decide com calma, e a imobiliária tem dever com as duas partes.</p></section>""",
 acao="Pergunte ao setor de locação se há algum imóvel alugado que o dono pensa em vender. Se houver, confira se a comunicação ao inquilino já foi feita.",
 relembre=("Quantos dias o inquilino tem para aceitar a compra, e por que a conversa deve começar antes?", "Trinta dias, aceitando a proposta inteira. É pouco tempo para organizar crédito do zero."),
 fonte=[L8245]),

dict(id="ge-15", semana=3, slug="15-pratica-mesa-de-encontros", titulo="Prática: a mesa de encontros", pratica=True,
 resumo="Vinte minutos por semana para cruzar cartas, clientes e imóveis.",
 html="""
<section class="bloco"><h2>O que é</h2>
<p>É uma reunião curta e fixa, com um representante do consórcio e um da imobiliária. O gestor conduz. O resultado é uma lista de encontros entre cliente e imóvel, cada um com dono e data.</p></section>
<section class="bloco"><h2>A pauta de 20 minutos</h2>
<table><tr><th>Tempo</th><th>Assunto</th></tr>
<tr><td>3 min</td><td>O que saiu da mesa passada: feito ou não feito</td></tr>
<tr><td>5 min</td><td>Clientes com crédito para usar: região, tipo e valor disponível</td></tr>
<tr><td>5 min</td><td>Imóveis novos e imóveis com dono que aceita carta</td></tr>
<tr><td>5 min</td><td>Cruzamento: no máximo cinco encontros, os mais prováveis</td></tr>
<tr><td>2 min</td><td>Quem liga, para quem e até quando</td></tr></table></section>
<section class="bloco"><h2>Regras da mesa</h2>
<ul><li>Só entra cliente com crédito confirmado e imóvel com autorização assinada.</li>
<li>Caso complicado sai da mesa e vai para uma conversa separada.</li>
<li>Se não houver nenhum encontro, a mesa define <b>o que captar</b>: a região e o valor mais pedidos pelos contemplados.</li>
<li>Tudo é registrado no Kuota no mesmo dia, com a próxima atividade.</li></ul>
<p class="regra">O sinal de que funciona é simples: a imobiliária passa a captar o que os nossos clientes procuram.</p></section>""",
 material=("Abrir a pauta para copiar", "../ferramentas.html#rituais"),
 acao="Marque a primeira mesa de encontros: dia, hora e as duas pessoas. Coloque na agenda como compromisso que se repete toda semana.",
 relembre=("Se a mesa de encontros não gerar nenhum encontro, o que ela decide?", "O que captar: a região, o tipo e o valor que os nossos clientes contemplados mais procuram.")),

# ---------------------------------------------------------------- semana 4
dict(id="ge-16", semana=4, slug="16-campanhas", titulo="Campanhas: uma pessoa, uma promessa, um próximo passo",
 resumo="O que o gestor cobra antes de liberar verba.",
 html="""
<section class="bloco"><h2>A pergunta que vem antes da arte</h2>
<p>Campanha boa fala com uma pessoa só. “Consórcio, imóveis, aluguel e investimentos” fala com ninguém. Antes de aprovar, o gestor pede quatro respostas:</p>
<table><tr><th>Pergunta</th><th>Exemplo</th></tr>
<tr><td>Para quem é?</td><td>Quem paga aluguel em Águas Claras e quer comprar em até três anos</td></tr>
<tr><td>O que ela ganha ao clicar?</td><td>Uma conta de quanto precisa para sair do aluguel</td></tr>
<tr><td>Quem atende, e em quanto tempo?</td><td>Consultor definido, primeira tentativa em até cinco minutos</td></tr>
<tr><td>Como saberemos que funcionou?</td><td>Análises marcadas, e não só curtidas ou contatos</td></tr></table></section>
<section class="bloco"><h2>Três campanhas que servem ao ecossistema</h2>
<ul><li><b>Sair do aluguel.</b> Leva ao planejamento com consórcio.</li>
<li><b>Imóvel captado.</b> Atrai comprador. Quem não compra aquele imóvel continua querendo um.</li>
<li><b>Quer vender ou alugar o seu imóvel?</b> Traz captação, e o dono pode virar cliente do consórcio.</li></ul></section>
<section class="bloco"><h2>O que não pode sair no anúncio</h2>
<ul><li>Data ou garantia de contemplação.</li>
<li>“Sem custo” ou “sem taxa”. Consórcio não tem juros de financiamento, mas tem taxa de administração.</li>
<li>Imóvel sem autorização do dono ou sem o número do Creci.</li>
<li>Imóvel já vendido usado como isca.</li></ul>
<p class="regra">Se a equipe não consegue atender os leads de hoje, a próxima campanha é organizar o atendimento.</p></section>""",
 acao="Pegue a campanha que está no ar e responda às quatro perguntas. Se alguma ficar sem resposta, é o que precisa mudar primeiro.",
 relembre=("Qual número mostra que a campanha funcionou?", "Análises marcadas. Curtidas e contatos sozinhos não dizem se a pessoa certa chegou.")),

dict(id="ge-17", semana=4, slug="17-triagem-do-lead", titulo="O lead pediu um imóvel. E agora?",
 resumo="Três perguntas mostram se o caminho é visita, carta contemplada ou plano.",
 html="""
<section class="bloco"><h2>Não responda só o que ele perguntou</h2>
<p>O lead escreve: “ainda está disponível?”. Quem responde apenas “sim” ou “não” encerra a conversa. No Método QR, o pedido é a primeira verdade. O motivo é a segunda, e é nela que a decisão acontece.</p></section>
<section class="bloco"><h2>As três perguntas</h2>
<ol><li><b>Motivo.</b> “O que fez você procurar um imóvel agora?”</li>
<li><b>Prazo.</b> “Até quando você precisa estar no imóvel?”</li>
<li><b>Recurso.</b> “Como você está pensando em pagar: à vista, financiado, com FGTS ou ainda não decidiu?”</li></ol>
<table><tr><th>O que ele respondeu</th><th>Caminho</th><th>Quem assume</th></tr>
<tr><td>Tem pagamento pronto e pressa</td><td>Visita ao imóvel</td><td>Corretor com Creci</td></tr>
<tr><td>Tem entrada e prazo curto, sem o crédito</td><td>Carta contemplada, junto com a visita</td><td>Consultor e corretor</td></tr>
<tr><td>Tem prazo e algum recurso para lance</td><td>Contemplação programada, com projeção</td><td>Consultor</td></tr>
<tr><td>Quer comprar em alguns anos</td><td>Consórcio novo</td><td>Consultor</td></tr>
<tr><td>Precisa morar já e não pode comprar</td><td>Aluguel, e um plano para depois</td><td>Locação, com retorno do consultor</td></tr></table></section>
<section class="bloco"><h2>Um cliente, um responsável</h2>
<p>Mesmo com duas equipes, o cliente tem <b>um</b> responsável principal, que é quem agenda e dá notícias. O outro entra quando é chamado. Sem isso, os dois ligam no mesmo dia ou ninguém liga.</p>
<p class="regra">Consórcio não é resposta para todo mundo. Quando financiar ou alugar for melhor para o cliente, diga. É assim que se ganha indicação.</p></section>""",
 acao="Abra cinco conversas recentes de leads de imóvel e veja se as três perguntas foram feitas. Anote qual delas a equipe mais esquece.",
 relembre=("Quais são as três perguntas da triagem?", "Motivo, prazo e recurso. Com elas você escolhe entre visita, carta contemplada, contemplação programada, consórcio novo ou aluguel.")),

dict(id="ge-18", semana=4, slug="18-construtoras", titulo="Construtoras: o que elas querem e o que nós levamos",
 resumo="Parceria boa resolve um problema da construtora, não só o nosso.",
 html="""
<section class="bloco"><h2>O problema do outro lado</h2>
<p>A construtora precisa vender no ritmo da obra e perde compradores que não conseguem financiamento ou não têm a entrada. Também paga caro por unidade pronta e parada. É aí que nós podemos ajudar.</p>
<table><tr><th>O que ela sente</th><th>O que podemos levar</th></tr>
<tr><td>Unidade pronta sem vender</td><td>Clientes contemplados que procuram imóvel novo</td></tr>
<tr><td>Comprador recusado no banco</td><td>Estudo de outro caminho, sem prometer aprovação</td></tr>
<tr><td>Comprador que só quer daqui a alguns anos</td><td>Um plano de consórcio para o próximo lançamento</td></tr>
<tr><td>Muita visita e pouca notícia</td><td>Retorno semanal com números</td></tr></table></section>
<section class="bloco"><h2>Comece pelo imóvel pronto</h2>
<p>O imóvel novo e pronto, com habite-se e matrícula individual, é o encaixe mais simples para a carta. No Distrito Federal, a primeira transmissão de imóvel novo edificado paga 1% de ITBI, contra 2% nos demais casos. É um argumento verdadeiro e fácil de mostrar.</p></section>
<section class="bloco"><h2>O que combinar por escrito</h2>
<ul><li>Quais unidades, com tabela e validade do preço.</li>
<li>Se a construtora aceita carta de crédito e em qual prazo recebe.</li>
<li>De quem é o cliente que nós levamos, e por quanto tempo.</li>
<li>Comissão, data de pagamento e quem emite nota.</li>
<li>Como os dados dos clientes são trocados, com autorização deles.</li></ul>
<p class="atencao">Só a direção assina parceria. O gestor prepara a conversa e traz a proposta pronta.</p></section>""",
 acao="Liste três construtoras com unidade pronta na região que os nossos clientes mais procuram. Escreva quem da equipe conhece alguém em cada uma.",
 relembre=("Por que começar a parceria pelo imóvel novo já pronto?", "Porque, com habite-se e matrícula individual, ele é o encaixe mais simples para a carta. Na planta há mais exigências.")),

dict(id="ge-19", semana=4, slug="19-imovel-na-planta", titulo="Imóvel na planta com consórcio: pode, mas com condições",
 resumo="As regras mudam por administradora. Saiba antes de levar o cliente ao estande.",
 html="""
<section class="bloco"><h2>Primeiro, a construtora está em ordem?</h2>
<p>A lei só permite vender unidade na planta depois do <b>registro da incorporação</b> no cartório de imóveis. O número desse registro deve constar da publicidade e dos contratos. Peça o número antes de divulgar. Sem registro, não há parceria.</p></section>
<section class="bloco"><h2>Depois, a administradora aceita?</h2>
<p>O imóvel na planta ainda não existe como garantia completa. Por isso quase todas pedem outro imóvel do cliente:</p>
<table><tr><th>Administradora</th><th>Imóvel na planta</th></tr>
<tr><td>Bradesco</td><td>Com outro imóvel do cliente em garantia, livre de ônus</td></tr>
<tr><td>Itaú</td><td>Com outra garantia, incorporação registrada e patrimônio de afetação averbado</td></tr>
<tr><td>Caixa</td><td>Com garantia complementar em imóvel urbano do cliente</td></tr>
<tr><td>CNP</td><td>Com outro imóvel urbano regularizado em garantia</td></tr>
<tr><td>Santander</td><td>Não aceita</td></tr></table>
<p><b>Patrimônio de afetação</b> quer dizer que o dinheiro e os bens daquela obra ficam separados dos demais negócios da construtora. É uma proteção para quem compra.</p></section>
<section class="bloco"><h2>O caminho mais usado</h2>
<p>Quem ainda não tem imóvel dificilmente terá outra garantia. Para esse cliente, uma opção a estudar é planejar a cota durante a obra e usar a carta quando a unidade ficar pronta. Isso exige três cuidados:</p>
<ul><li>A contemplação não tem data certa, e a entrega das chaves tem.</li>
<li>O contrato com a construtora continua valendo se a carta não sair a tempo.</li>
<li>O cliente precisa de um plano reserva para pagar o saldo na entrega.</li></ul>
<p class="regra">Se não existe plano reserva, não junte a cota com a entrega da obra. Explique o risco e ofereça um imóvel pronto.</p></section>""",
 acao="Escolha um lançamento da nossa região e procure o número do registro da incorporação no anúncio. Achou? Anote. Não achou? Pergunte à construtora.",
 relembre=("Um cliente sem nenhum imóvel quer usar a carta na planta. Qual é a dificuldade?", "As administradoras que aceitam pedem outro imóvel em garantia. Para ele, o imóvel pronto costuma ser o caminho."),
 fonte=[L4591, MANUAL]),

dict(id="ge-20", semana=4, slug="20-pratica-reuniao-construtora", titulo="Prática: a primeira reunião com a construtora", pratica=True,
 resumo="Uma página de preparo e trinta minutos de conversa.",
 html="""
<section class="bloco"><h2>Prepare uma página</h2>
<ol><li>Quem somos, em duas linhas: consórcio, cartas contempladas e imobiliária inscrita no Creci.</li>
<li>Quantos clientes nossos procuram imóvel naquela região e em qual faixa de valor. Só números, sem nomes.</li>
<li>Uma proposta de teste: poucas unidades prontas, por 60 dias.</li></ol></section>
<section class="bloco"><h2>Conduza com perguntas</h2>
<ul><li>“Quais unidades estão paradas há mais tempo?”</li>
<li>“Por que os clientes desistem depois da visita?”</li>
<li>“Vocês já receberam por carta de consórcio? Como foi?”</li>
<li>“O que faria essa parceria valer a pena para vocês em 60 dias?”</li></ul>
<p>Ouça mais do que fala. A resposta sobre a carta mostra se há medo de prazo, e você já sabe explicar isso desde a aula 13.</p></section>
<section class="bloco"><h2>Saia com um próximo passo</h2>
<p class="fala">“Vou te mandar até amanhã um resumo do que conversamos, com as unidades do teste e as condições. Podemos falar na quinta, às 10h, para fechar os detalhes com a direção?”</p>
<p>Depois dos 60 dias, compare: quantos clientes levamos, quantos visitaram, quantos compraram e quantas cotas nasceram dali. Continue só com o que deu resultado.</p></section>""",
 acao="Ensaie a reunião com um colega no papel da construtora, em dez minutos. Depois peça à direção autorização para marcar a primeira de verdade.",
 relembre=("Qual é o tamanho certo da primeira proposta para uma construtora?", "Um teste pequeno: poucas unidades prontas, por 60 dias, com números para comparar no final.")),

# ---------------------------------------------------------------- semana 5
dict(id="ge-21", semana=5, slug="21-um-funil-so", titulo="Um funil só, com origem e prazo",
 resumo="Saiba de onde o cliente veio, onde ele está e há quanto tempo está parado.",
 html="""
<section class="bloco"><h2>Todo mundo no mesmo quadro</h2>
<p>Planilha da locação, caderno do corretor e Kuota do consultor são três versões do mesmo cliente. O cliente que tem interesse em consórcio entra no Kuota, com responsável, etapa e próxima atividade.</p></section>
<section class="bloco"><h2>Marque a origem do mesmo jeito</h2>
<p>Escolha seis nomes e não mude. Escreva a origem na primeira linha da anotação, até a direção definir um campo próprio:</p>
<table><tr><th>Origem</th><th>Quem é</th></tr>
<tr><td>Base inquilino</td><td>Aluga um imóvel conosco</td></tr>
<tr><td>Base proprietário</td><td>Tem imóvel administrado por nós</td></tr>
<tr><td>Imóvel captado</td><td>Chegou por um imóvel à venda, como dono ou comprador</td></tr>
<tr><td>Campanha</td><td>Veio de anúncio, com o nome da campanha</td></tr>
<tr><td>Construtora</td><td>Veio de parceria, com o nome da empresa</td></tr>
<tr><td>Indicação</td><td>Com o nome de quem indicou</td></tr></table></section>
<section class="bloco"><h2>O quadro do funil</h2>
<p>Para cada etapa, combine com a equipe o que confirmar, quanto tempo o cliente pode ficar ali e por que se perde. Os prazos abaixo seguem as cadências da trilha do corretor. São um ponto de partida para vocês ajustarem.</p>
<table><tr><th>Etapa no Kuota</th><th>Só avança quando</th><th>Prazo máximo</th><th>Perda mais comum</th></tr>
<tr><td>Lead e primeiro contato</td><td>Houve conversa e ele contou o objetivo</td><td>14 dias, a cadência inteira</td><td>Sem contato após a cadência</td></tr>
<tr><td>Diagnóstico</td><td>Crédito, parcela, recursos, prazo e quem decide estão anotados</td><td>9 dias</td><td>A parcela não cabe, mesmo com ajuste</td></tr>
<tr><td>Reunião</td><td>Ele entendeu os custos e as condições</td><td>Até a data marcada</td><td>Desistiu do projeto</td></tr>
<tr><td>Proposta</td><td>O contrato foi formalizado e o primeiro pagamento, confirmado</td><td>9 dias</td><td>Escolheu um concorrente</td></tr></table>
<p>Quem adiou com data não é perda. Pause no Kuota e retome no dia combinado.</p>
<p class="regra">Prazo vencido pede uma decisão: marcar o próximo passo, pausar com data ou encerrar com o motivo real. Nunca pressão nem falsa urgência.</p></section>
<section class="bloco"><h2>A passagem de bastão em quatro linhas</h2>
<p class="fala">“Origem: base inquilino. Quer: comprar em Taguatinga em até dois anos. Já falamos: aluguel mais parcela durante a espera. Próximo passo: consultor liga hoje às 16h.”</p>
<p>O teste é o do Método QR: outra pessoa lê a anotação e continua o atendimento sem perguntar nada.</p>
<p class="regra">Bastão só foi passado quando o outro confirmou que pegou. Até lá, o cliente ainda é seu.</p></section>""",
 material=("Montar o quadro do funil da equipe", "../ferramentas.html#quadro"),
 acao="Abra dez leads ativos no Kuota. Confira quantos têm origem escrita e quantos já passaram do prazo da etapa. Resolva o mais antigo.",
 relembre=("Quando a passagem de bastão está realmente feita?", "Quando o colega confirma que assumiu. Até lá, o cliente continua com quem passou."),
 fonte=[CANVAS]),

dict(id="ge-22", semana=5, slug="22-o-painel-do-gestor", titulo="O painel do gestor: poucos números, toda semana",
 resumo="Sete números bastam para saber onde o ecossistema trava.",
 html="""
<section class="bloco"><h2>Os sete números</h2>
<table><tr><th>Número da semana</th><th>O que ele revela</th></tr>
<tr><td>1. Contatos feitos na base</td><td>Se a rotina aconteceu</td></tr>
<tr><td>2. Conversas de verdade</td><td>Se a lista e o horário são bons</td></tr>
<tr><td>3. Análises marcadas</td><td>Se a abordagem funciona</td></tr>
<tr><td>4. Propostas apresentadas</td><td>Se o diagnóstico está bem feito</td></tr>
<tr><td>5. Cotas vendidas e crédito</td><td>O resultado</td></tr>
<tr><td>6. Imóveis captados que aceitam carta</td><td>Se há destino para o crédito</td></tr>
<tr><td>7. Encontros entre carta e imóvel</td><td>Se as duas equipes conversam</td></tr></table></section>
<section class="bloco"><h2>A meta de trás para frente</h2>
<p>Comece pela venda e volte etapa por etapa. Assim a equipe recebe uma meta de avanço, que ela controla, e não só um valor no fim do mês.</p>
<div class="calc"><div class="titulo">Exemplo: meta de 4 cotas no mês, com as hipóteses da trilha do corretor</div><ol>
<li>Uma venda em cada 5 propostas: 4 × 5 = <span class="res">20 propostas</span></li>
<li>50% das reuniões viram proposta: 20 ÷ 0,5 = <span class="res">40 reuniões</span></li>
<li>50% dos diagnósticos viram reunião: 40 ÷ 0,5 = <span class="res">80 diagnósticos</span></li>
<li>50% das conversas viram diagnóstico: 80 ÷ 0,5 = <span class="res">160 conversas</span></li>
<li>20% dos contatos viram conversa: 160 ÷ 0,2 = <span class="res">800 contatos</span></li></ol></div>
<p>São hipóteses de planejamento, e o fechamento é só um exemplo. Depois de quatro semanas, troque tudo pelos números da sua equipe.</p></section>
<section class="bloco"><h2>Melhore a passagem antes de aumentar o volume</h2>
<p>Se a equipe passar de uma venda em cada 5 propostas para uma em cada 4, as mesmas 4 cotas pedem 640 contatos, e não 800. São 160 contatos a menos, só com um diagnóstico melhor.</p>
<p>Isso pesa ainda mais na base de aluguéis. Ela é limitada, e contato sem motivo desgasta quem já confia em nós.</p>
<p>Se há muita conversa e pouca análise marcada, treine a abordagem. Se há muita proposta e pouca venda, treine o diagnóstico.</p>
<p class="regra">Resultado se comemora. Atividade se cobra. Passagem se treina.</p></section>""",
 material=("Calcular a meta de trás para frente", "../ferramentas.html#meta"),
 acao="Coloque a meta do mês na calculadora, com os números que você tem. Escolha uma passagem para a equipe melhorar primeiro.",
 relembre=("Muita conversa e pouca análise marcada: o que treinar?", "A abordagem. O problema está na passagem da conversa para o agendamento, e não na quantidade de contatos."),
 fonte=[CANVAS]),

dict(id="ge-23", semana=5, slug="23-rituais-da-semana", titulo="Os rituais que fazem a rotina andar",
 resumo="Dez minutos por dia, vinte por semana e uma hora por mês.",
 html="""
<section class="bloco"><h2>Ritual é compromisso, não é reunião extra</h2>
<p>Já temos a abertura das 8h30 e o fechamento das 17h50. O ecossistema entra dentro desses horários, com poucos encontros a mais:</p>
<table><tr><th>Quando</th><th>Ritual</th><th>O que sai dele</th></tr>
<tr><td>Todo dia, 8h15</td><td>Seu estudo de 10 minutos</td><td>Uma ação para fazer hoje</td></tr>
<tr><td>Todo dia, 8h30</td><td>Abertura com a equipe</td><td>Três prioridades, uma delas da base ou dos imóveis</td></tr>
<tr><td>Quarta</td><td>Mesa de encontros, 20 min</td><td>Até cinco encontros com dono e data</td></tr>
<tr><td>Sexta</td><td>Painel da semana, 15 min</td><td>Clientes parados resolvidos e uma passagem para melhorar</td></tr>
<tr><td>Todo mês</td><td>Revisão com a direção, uma hora</td><td>O que continua, o que para e o que começa</td></tr></table></section>
<section class="bloco"><h2>Como não deixar morrer</h2>
<ul><li><b>Hora fixa.</b> Ritual que muda de hora toda semana some em um mês.</li>
<li><b>Começa sem quem atrasou.</b> E termina no horário.</li>
<li><b>Termina com nome e data.</b> Sem isso foi só conversa.</li>
<li><b>Tem substituto.</b> Se você faltar, alguém conduz.</li></ul>
<p>Na sexta, termine com uma pergunta para a equipe: “O que podemos melhorar um pouco na semana que vem?” Escolham uma mudança pequena, testem com uma pessoa e só depois passem para todos.</p>
<p class="regra">Se precisar cortar, corte a pauta. Nunca o ritual.</p></section>""",
 material=("Abrir as pautas prontas", "../ferramentas.html#rituais"),
 acao="Coloque os cinco rituais na sua agenda agora, com repetição. Escreva quem é o seu substituto na mesa de encontros.",
 relembre=("O que toda reunião precisa ter no final?", "Nome e data para cada combinado. Sem isso, foi só conversa.")),

dict(id="ge-24", semana=5, slug="24-desenvolver-a-equipe", titulo="Desenvolver a equipe: observar, treinar, acompanhar",
 resumo="O gestor multiplica quando ensina, e não quando atende no lugar.",
 html="""
<section class="bloco"><h2>A armadilha do bom vendedor</h2>
<p>Quem virou gestor costuma ser quem vendia bem. Na pressão, assume o cliente e fecha. Resolve o dia e atrasa a equipe, porque ninguém aprendeu. Entre junto na conversa quando for preciso, mas devolva a condução.</p></section>
<section class="bloco"><h2>O ciclo de uma semana</h2>
<ol><li><b>Observe</b> um atendimento de cada pessoa. Só escute e anote.</li>
<li><b>Escolha um ponto.</b> Um só, o que mais muda o resultado.</li>
<li><b>Treine</b> por dez minutos, com simulação. Você faz primeiro, ele repete.</li>
<li><b>Acompanhe</b> na semana seguinte se o ponto melhorou.</li></ol>
<p>Para dar o retorno, use fato, efeito e pedido:</p>
<p class="fala">“Na ligação de ontem, você falou da parcela antes de perguntar o objetivo. O cliente passou a comparar só preço. Na próxima, faça as três perguntas primeiro. Vamos treinar agora?”</p></section>
<section class="bloco"><h2>Ensine as duas línguas</h2>
<table><tr><th>Quem</th><th>Precisa aprender</th></tr>
<tr><td>Corretor de imóveis</td><td>Explicar o consórcio em uma frase e reconhecer quem precisa de um plano</td></tr>
<tr><td>Consultor de consórcio</td><td>Reconhecer uma captação e saber qual imóvel a carta compra</td></tr>
<tr><td>Equipe de locação</td><td>Perceber os sinais da base e passar o bastão sem vender</td></tr></table>
<p class="regra">Regra de divisão de comissão entre as equipes precisa estar escrita antes do primeiro negócio em conjunto. Quem define é a direção.</p></section>""",
 acao="Observe um atendimento hoje. Escreva o fato, o efeito e o pedido, e marque os dez minutos de treino.",
 relembre=("Quais são as três partes de um bom retorno?", "Fato, efeito e pedido. O que aconteceu, o que causou e o que fazer na próxima.")),

dict(id="ge-25", semana=5, slug="25-plano-de-90-dias", titulo="Seu plano de 90 dias e a avaliação final", pratica=True,
 resumo="Três meses, uma prioridade por mês e uma conversa com a direção.",
 html="""
<section class="bloco"><h2>O plano</h2>
<table><tr><th>Quando</th><th>Foco</th><th>Pronto quando</th></tr>
<tr><td>Mês 1</td><td>Organizar a casa: origem marcada, lista da base e quadro do funil</td><td>Todo lead ativo tem origem, responsável e próxima atividade, e nenhum passou do prazo sem decisão</td></tr>
<tr><td>Mês 2</td><td>Ligar carta e imóvel: mesa de encontros toda semana</td><td>Quatro mesas feitas e o painel com os números reais</td></tr>
<tr><td>Mês 3</td><td>Abrir a porta de fora: uma campanha ou uma construtora em teste</td><td>Teste avaliado com números e decisão de continuar ou parar</td></tr></table>
<p>Comece pelo diagnóstico: repita as doze perguntas e compare com a nota do dia 5. Se outra porta estiver mais fraca, ajuste a ordem dos meses.</p></section>
<section class="bloco"><h2>Avaliação final</h2>
<p>Responda por escrito e depois confira. Leve as respostas para a conversa com a direção.</p>
<details><summary>Um inquilino paga R$ 1.800 de aluguel e quer uma cota com parcela de R$ 1.220. O que você confirma primeiro?</summary><p>Se ele consegue pagar R$ 3.020 por mês até contemplar e comprar, e se o plano cabe também depois do reajuste.</p></details>
<details><summary>O consultor sem Creci pode levar o cliente para negociar o imóvel?</summary><p>Não. Ele registra o interesse e passa ao corretor inscrito, que faz a visita e a negociação.</p></details>
<details><summary>O dono quer vender o imóvel alugado. Qual é o primeiro passo?</summary><p>Comunicar o inquilino por escrito, com todas as condições. Ele tem 30 dias para aceitar.</p></details>
<details><summary>A construtora quer vender na planta para clientes com carta. O que você verifica?</summary><p>O registro da incorporação e a regra da administradora, que em geral pede outro imóvel em garantia. A Santander não aceita.</p></details>
<details><summary>A equipe faz muitas propostas e vende pouco. Onde você age?</summary><p>No diagnóstico. A proposta está saindo antes de entender objetivo, prazo e recurso.</p></details>
<details><summary>A meta é de 4 cotas e a equipe fecha uma em cada 5 propostas. Quantas propostas são necessárias?</summary><p>Vinte. Antes de pedir mais contatos, veja se dá para melhorar o diagnóstico: com uma venda em cada 4 propostas, bastam 16.</p></details>
<details><summary>Como o ecossistema favorece o consórcio?</summary><p>Aluguéis, imóveis, campanhas e construtoras trazem pessoas com um objetivo de moradia ou patrimônio. O consórcio é o meio planejado de realizar, e cada compra abre novo aluguel, nova venda ou nova indicação.</p></details></section>
<section class="bloco"><h2>Depois do dia 25</h2>
<p>Os dez minutos continuam. Toda segunda, refaça uma aula ligada ao ponto fraco da semana. Nos outros dias, use o tempo para observar, treinar e olhar o painel.</p></section>""",
 material=("Montar o plano de 90 dias", "../ferramentas.html#plano"),
 acao="Preencha o plano de 90 dias e marque a conversa de 30 minutos com a direção para apresentar.",
 relembre=None),
]
