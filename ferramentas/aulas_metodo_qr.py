# Conteúdo do treinamento "Método QR no consórcio" (treinamento à parte, em metodo-qr/).
# Base: estudo da Universidade QR (Guilherme Machado), dez/2026, traduzido para a venda de cartas de consórcio.
# Para mudar uma aula: edite aqui e rode `python3 ferramentas/gerar_metodo_qr.py .` e
# `python3 ferramentas/narracao.py . --qr` (só regrava o que mudou).

ETAPAS_QR = {
    1: ("Fundamentos do método", "Parte 1", "O que é o Método QR, as regras da casa, o funil e a mentalidade do atendimento."),
    2: ("A conversa", "Parte 2", "Abertura, diagnóstico, apresentação da carta e objeções."),
    3: ("Depois da conversa", "Parte 3", "Cadência, retomada, registro no Kuota, pós-venda e avaliação."),
}

AULAS_QR = [
dict(
 id="qr-01-metodo", etapa=1, slug="01-o-metodo-e-as-regras", titulo="O Método QR e as regras da casa",
 resumo="O que o método busca, por que ele funciona no consórcio e as regras do Grupo Capital DF que nenhuma técnica substitui.",
 tempo="10 min",
 objetivos=["Entender a fórmula do Método QR: jornada curta, menos desgaste e alta conversão.",
            "Saber onde este treinamento se encaixa na trilha do corretor.",
            "Conhecer as regras fixas da casa para toda conversa com cliente."],
 html="""
<section class="bloco"><h2>De onde vem este treinamento</h2>
<p>O Método QR foi criado pelo Guilherme Machado para o mercado imobiliário e é ensinado na Universidade QR. O Grupo Capital DF estudou todos os cursos da plataforma e traduziu o que serve para a venda de cartas de consórcio.</p>
<p>Na trilha do corretor, a aula 10 apresenta o QR em vinte minutos. Este treinamento aprofunda o método, com as técnicas, os exemplos e os roteiros que faltavam. Faça a trilha primeiro e use este treinamento como o passo seguinte.</p></section>

<section class="bloco"><h2>A fórmula do método</h2>
<p>O QR resume o resultado em uma fórmula: <b>resultado do cliente é igual a jornada de compra curta, mais menos desgaste emocional, mais alta conversão</b>. O cliente que chega no mês decide no mês, sem pressão e sem idas e vindas.</p>
<div class="grade">
<div><b>Jornada curta</b>Cada contato leva o cliente para a próxima etapa, com data marcada.</div>
<div><b>Menos desgaste</b>Nada de insistência, áudio longo ou cobrança. O cliente se sente ouvido.</div>
<div><b>Alta conversão</b>Medir quantos avançam de uma etapa para a outra, e não só quantos compram.</div></div>
<p>Para o QR, vender é a arte de perguntar. O cliente não procura um consórcio. Ele procura sair do aluguel, fugir do juro do banco ou construir patrimônio. As perguntas descobrem a dor, e a carta é o remédio.</p></section>

<section class="bloco"><h2>As regras da casa</h2>
<p>Estas regras valem acima de qualquer técnica deste treinamento:</p>
<ul><li><b>Uma cota por proposta.</b> Enviar ao cliente uma carta já definida, nunca duas opções.</li>
<li><b>Nada de promessa.</b> Não prometer data de contemplação nem ágio.</li>
<li><b>Valores confirmados.</b> Crédito, entrada, parcela, lance e FGTS confirmados na conversa do cliente antes de propor.</li>
<li><b>Respeito ao tempo do cliente.</b> Quem pediu para esperar não recebe insistência; quem disse não sai pelo protocolo de perda.</li>
<li><b>Assinatura.</b> Mensagens assinadas com Grupo Capital DF e, na linha de baixo, o site grupocapitaldf.com.br.</li>
<li><b>Conversa inteira.</b> Ler toda a conversa antes de responder, para a resposta ficar ajustada ao que o cliente disse.</li>
<li><b>Textos aprovados.</b> Mensagens novas e mudanças nos textos do Kuota só depois da aprovação da gestão.</li></ul>
<p class="regra">Persuasão é estimular o que já existe no cliente, a favor dele. Manipulação beneficia só o vendedor. O QR busca a recomendação, não só a venda.</p></section>
"""),

dict(
 id="qr-02-funil", etapa=1, slug="02-funil-e-proxima-etapa", titulo="O funil de seis etapas e a próxima etapa",
 resumo="Cada etapa é um fechamento. O foco é sempre levar o cliente para a etapa seguinte, no mesmo dia sempre que possível.",
 tempo="10 min",
 objetivos=["Conhecer as seis etapas do funil no consórcio.",
            "Trocar o foco na venda pelo foco na próxima etapa.",
            "Saber as metas de tempo e de conversão que o método recomenda."],
 html="""
<section class="bloco"><h2>As seis etapas</h2>
<table><tr><th>Etapa</th><th>O que é no consórcio</th></tr>
<tr><td>1. Lead</td><td>O contato chega: lista, base fria, anúncio ou indicação.</td></tr>
<tr><td>2. Atendimento</td><td>A primeira conversa de verdade, pela Sarah ou pelo corretor.</td></tr>
<tr><td>3. Agendamento</td><td>A ligação de análise marcada, com dia e hora.</td></tr>
<tr><td>4. Ligação de análise</td><td>O diagnóstico, onde a carta certa é escolhida.</td></tr>
<tr><td>5. Proposta</td><td>Uma cota, com os valores confirmados.</td></tr>
<tr><td>6. Venda</td><td>Assinatura e transferência.</td></tr></table></section>

<section class="bloco"><h2>Cada etapa é um fechamento</h2>
<p>O erro mais comum é tentar vender na primeira mensagem. O QR chama isso de pedir em casamento na paquera. Em cada etapa, o objetivo é um só: levar o cliente para a etapa seguinte.</p>
<ul><li>No atendimento, o objetivo é marcar a ligação de análise. Não é mandar proposta.</li>
<li>Na ligação, o objetivo é o diagnóstico e a escolha da carta. Não é fechar a qualquer custo.</li>
<li>Na proposta, o objetivo é a decisão com data. Não é mandar a proposta e esperar.</li></ul>
<p>O maior gargalo de quase toda equipe está entre o atendimento e o agendamento. É ali que o método mais faz diferença.</p></section>

<section class="bloco"><h2>Metas que o método recomenda</h2>
<ul><li>Responder o lead novo em até 15 minutos, com qualidade. Rapidez sem qualidade não vale nada.</li>
<li>O lead que entra no dia chega pelo menos ao agendamento no mesmo dia.</li>
<li>Perto de 30% dos atendidos com ligação de análise marcada.</li>
<li>Cobrar e medir a conversão entre etapas, e não só a venda do mês.</li></ul>
<p class="regra">A Sarah faz o pré-atendimento: aquece o cliente e marca a ligação. Ela não pede renda nem lance no início. Quem diagnostica é o corretor, na ligação.</p></section>

<section class="bloco"><h2>O balde furado</h2>
<p>Muita equipe acha que precisa de mais leads. Quase sempre o problema é o balde furado: os clientes que já responderam se perdem no meio do funil. Antes de buscar mais contatos, cuide de quem já está conversando com você.</p></section>
"""),

dict(
 id="qr-03-mentalidade", etapa=1, slug="03-mentalidade-e-conceitos", titulo="Mentalidade e os conceitos do QR",
 resumo="Os conceitos que mudam a postura no atendimento: ser interessante, ouvir de verdade, usar as palavras do cliente e achar a segunda verdade.",
 tempo="12 min",
 objetivos=["Conhecer os conceitos que o QR usa no dia a dia.",
            "Separar o pedido do cliente (primeira verdade) do motivo real (segunda verdade).",
            "Atender com a mesma energia do primeiro atendimento."],
 html="""
<section class="bloco"><h2>Os conceitos</h2>
<div class="grade">
<div><b>Ander</b>Cada atendimento com a mesma emoção do primeiro, mesmo no fim do dia.</div>
<div><b>Denise</b>Seja interessante, não interesseiro. Traga uma informação que o cliente não tem e que importa para ele.</div>
<div><b>Diego</b>Cale as vozes internas, o ego e os julgamentos, para ouvir o cliente de verdade.</div>
<div><b>Erva daninha</b>Só sei o que o cliente fala. Use as palavras dele, não as suas.</div>
<div><b>Juiz</b>Não julgue o cliente pela aparência, pelo carro ou pelas crenças.</div>
<div><b>Homer Simpson</b>Autorresponsabilidade: nada de culpar o mercado ou o cliente.</div></div>
<p>Exemplo do conceito Denise no consórcio: explicar a diferença entre crédito total e crédito líquido, ou como fica a parcela depois da contemplação. É uma informação que o cliente não tem e que muda a decisão dele.</p></section>

<section class="bloco"><h2>Primeira e segunda verdade</h2>
<p>A primeira verdade é o que o cliente pede: “quero uma carta de trezentos mil”. É racional. A segunda verdade é o porquê: “não aguento mais pagar aluguel e meu filho vai nascer”. É emocional, e aparece quando o cliente para para pensar.</p>
<p>A decisão acontece na segunda verdade. Por isso o QR insiste: isole a dor principal. Quem pede cinco coisas não encontra solução; quem resolve uma dor fecha.</p>
<p class="fala">“O que te fez procurar isso agora, e não no ano passado?”</p></section>

<section class="bloco"><h2>Ouvir e escutar</h2>
<p>Escutar é perceber o som. Ouvir é entender o que o cliente quis dizer. No telefone, ouvir significa não interromper, anotar as palavras exatas e devolver a fala dele antes de responder.</p>
<p>O QR lembra que o que vende é a confiança, não o produto. A confiança nasce quando o cliente percebe que foi entendido.</p></section>

<section class="bloco"><h2>Errar com consciência</h2>
<p>Informação só vira conhecimento quando é aplicada. Você vai errar no começo. O método pede que você erre com consciência: perceba o erro, ajuste e tente de novo na próxima ligação.</p></section>
"""),

dict(
 id="qr-04-abertura", etapa=2, slug="04-abertura", titulo="A abertura: os primeiros segundos",
 resumo="Como abrir a ligação e a mensagem sem pedir licença, combinar o objetivo e ganhar o direito de perguntar.",
 tempo="12 min + role-play",
 objetivos=["Abrir a conversa indo direto ao motivo, com o nome do cliente.",
            "Combinar o tempo e o objetivo da conversa.",
            "Evitar as palavras que tiram a sua autoridade."],
 html="""
<section class="bloco"><h2>O que não fazer</h2>
<p>As primeiras frases decidem se o cliente vai continuar. Evite pedir licença para falar e evite frases vazias:</p>
<ul><li>“Tudo bem?”, “É uma boa hora?”, “Tem um minuto?”, “Desculpe incomodar”.</li>
<li>“Estou retornando seu contato” como primeira frase.</li>
<li>“Você já conhece a nossa empresa?”</li></ul>
<p>Essas frases devolvem o controle ao cliente antes de você dizer por que ligou.</p></section>

<section class="bloco"><h2>A abertura que funciona</h2>
<p class="fala">“[Nome], aqui é [seu nome], do Grupo Capital DF. Você pediu informação sobre uma carta de crédito para imóvel. Essa conversa leva uns quatro minutos. Você tem alguma limitação de horário agora?”</p>
<p>O número quebrado prende a atenção e mostra respeito pelo tempo do cliente. Se ele tiver pressa, não brigue com isso:</p>
<p class="fala">“Claro. Qual informação você quer agora? E já deixo marcado um horário melhor para a gente terminar.”</p>
<h3>Combine o objetivo</h3>
<p class="fala">“A ideia é entender o que você busca e ver se uma carta contemplada faz sentido para você. Se fizer, já deixamos a análise marcada. É isso que você espera da conversa?”</p></section>

<section class="bloco"><h2>Ganhe o direito de perguntar</h2>
<p>Perguntar sem contexto parece interrogatório. O QR ensina a perguntar com ganho: diga ao cliente o que ele ganha com a pergunta.</p>
<p class="fala">“Para eu ser objetivo e não te mostrar o que não é para você, posso te fazer duas perguntas rápidas?”</p>
<p class="fala">“Para eu achar a melhor forma de pagamento para você, me conta: hoje você paga aluguel?”</p>
<p>O conceito Uga-Uga explica o porquê: o cliente baixa a guarda quando percebe você como um igual, alguém que quer ajudar, e não um vendedor querendo empurrar algo.</p></section>

<section class="bloco"><h2>Palavras que tiram autoridade</h2>
<p>Troque “mas” por “e”. Evite “se”, “tentar”, “esperança”, “na verdade”, “basicamente” e “eu garanto”. Quem diz “vou tentar” passa insegurança; quem diz “te ligo amanhã às 10h” conduz a conversa.</p></section>

<section class="bloco"><h2>Role-play (em dupla, 3 minutos)</h2>
<p>O colega é um cliente que respondeu a Sarah dizendo “quero saber mais”. Faça a abertura completa: nome, motivo, tempo e objetivo combinado. O colega avalia: você pediu licença em algum momento? Ficou claro por que ligou?</p></section>
"""),

dict(
 id="qr-05-diagnostico", etapa=2, slug="05-diagnostico", titulo="O diagnóstico: SPIN, qualificação e a nota de zero a dez",
 resumo="As perguntas que levam do pedido à dor, a qualificação financeira e as perguntas que revelam o que trava a decisão.",
 tempo="15 min + role-play",
 objetivos=["Fazer as quatro perguntas do SPIN na linguagem do consórcio.",
            "Qualificar orçamento, decisor, necessidade e prazo.",
            "Usar a nota de zero a dez para descobrir a objeção real."],
 html="""
<section class="bloco"><h2>SPIN no consórcio</h2>
<table><tr><th>Tipo</th><th>Exemplo de pergunta</th></tr>
<tr><td>Situação</td><td>Hoje você mora de aluguel? Quanto paga por mês?</td></tr>
<tr><td>Problema</td><td>Fora a parcela, o que mais pesa para você na escolha da carta?</td></tr>
<tr><td>Implicação</td><td>Se ficar mais um ano no aluguel, quanto isso soma?</td></tr>
<tr><td>Necessidade</td><td>Se a gente achar uma carta com parcela perto do seu aluguel, isso resolveria para você?</td></tr></table>
<p>Leia o Kuota antes de ligar e pergunte só o que falta. Pergunta repetida mostra que ninguém ouviu o cliente.</p>
<p>Duas ou três perguntas bem feitas valem mais que dez. Se a pergunta não trouxe a resposta, mude a pergunta, não o objetivo.</p></section>

<section class="bloco"><h2>Implicação em números</h2>
<div class="calc"><div class="titulo">Aluguel de R$ 2.500 por mais 3 anos</div><ol><li>2.500 × 36 meses = <span class="res">R$ 90.000</span> pagos sem ficar com nada</li></ol></div>
<p class="fala">“Se continuar no aluguel por mais três anos, você terá pago noventa mil reais e não terá nada seu. Como você vê isso?”</p></section>

<section class="bloco"><h2>Qualificação: orçamento, decisor, necessidade e prazo</h2>
<ul><li><b>Orçamento:</b> entrada disponível, FGTS e parcela máxima. Pergunte direto quanto a mais a pessoa consegue, sem sugerir de onde tirar dinheiro.</li>
<li><b>Decisor:</b> “Você decide sozinho ou com mais alguém?” Se for com o cônjuge ou o sócio, marque a próxima conversa com os dois.</li>
<li><b>Necessidade:</b> o porquê do cliente, com as palavras dele.</li>
<li><b>Prazo:</b> “Para quando você precisa disso?”</li></ul>
<p class="regra">Interesse não é capacidade. Antes de qualquer proposta, confirme lance, FGTS, entrada e documentos. Proposta sem esses dados vira cliente que some.</p></section>

<section class="bloco"><h2>Perguntas que revelam a dor</h2>
<p class="fala">“De zero a dez, que nota você dá para as propostas que já viu? Por quê?”</p>
<p class="fala">“Como foi a última vez que você comprou um imóvel ou um carro?”</p>
<p class="fala">“O que precisaria acontecer para essa nota subir dois pontos?”</p>
<p>A resposta da última pergunta é a objeção real. É sobre ela que você vai trabalhar.</p></section>

<section class="bloco"><h2>Recapitule nas palavras do cliente</h2>
<p>Antes de apresentar qualquer carta, devolva tudo o que ouviu, devagar, pedindo confirmação. O QR chama isso de De Volta para o Futuro.</p>
<p class="fala">“Deixa eu ver se entendi: você paga dois mil e quinhentos de aluguel, quer um apartamento de trezentos mil, tem setenta mil de entrada mais o FGTS e decide junto com a sua esposa. É isso?”</p>
<p>Se o cliente disser “não” em algum ponto, pare, volte e peça para ele explicar de novo.</p></section>

<section class="bloco"><h2>Role-play (em dupla, 5 minutos)</h2>
<p>O cliente diz: “Quero uma carta de R$ 400 mil, me manda a simulação.” Não mande. Faça uma pergunta de cada tipo do SPIN, qualifique o orçamento e o decisor e recapitule. O colega avalia: você chegou à segunda verdade?</p></section>
"""),

dict(
 id="qr-06-apresentacao", etapa=2, slug="06-apresentacao-da-carta", titulo="A apresentação da carta: CVB e as seis motivações",
 resumo="Como apresentar a carta pelo benefício ligado ao porquê do cliente e falar com cada tipo de motivação.",
 tempo="12 min",
 objetivos=["Usar a técnica CVB: característica, vantagem e benefício.",
            "Reconhecer as seis motivações de compra e falar com cada uma.",
            "Usar os gatilhos de decisão com honestidade."],
 html="""
<section class="bloco"><h2>Técnica CVB</h2>
<table><tr><th>Camada</th><th>Exemplo no consórcio</th><th>O que o cliente sente</th></tr>
<tr><td>Característica</td><td>Carta contemplada de trezentos mil reais.</td><td>Preço alto.</td></tr>
<tr><td>Vantagem</td><td>Sem juros e já contemplada.</td><td>Não preciso disso.</td></tr>
<tr><td>Benefício</td><td>A parcela fica perto do aluguel que você paga, e o imóvel é seu.</td><td>Aceitação e decisão.</td></tr></table>
<p>Só existe benefício depois de perguntar por que o cliente quer aquilo. O erro do iniciante é contar tudo o que sabe. A regra do QR é saber tudo do que o cliente quer saber.</p></section>

<section class="bloco"><h2>As seis motivações de compra</h2>
<table><tr><th>Motivação</th><th>Como falar</th></tr>
<tr><td>Investidor</td><td>Dados de fonte confiável e números claros, sem prometer ágio.</td></tr>
<tr><td>Evitar perda</td><td>Administradora sólida, regulação do Banco Central e contrato.</td></tr>
<tr><td>Evitar dor</td><td>A gente cuida da papelada para você.</td></tr>
<tr><td>Prazer</td><td>O imóvel ou o carro em uso, no dia a dia da família.</td></tr>
<tr><td>Aprovação social</td><td>Conquista e patrimônio.</td></tr>
<tr><td>Autorrealização</td><td>Elogiar o gesto, como os pais que compram para os filhos.</td></tr></table>
<p>A motivação aparece nas palavras do cliente. Quem pergunta de rentabilidade é investidor; quem pergunta se é seguro quer evitar perda.</p></section>

<section class="bloco"><h2>Gatilhos com honestidade</h2>
<ul><li><b>Perda:</b> mostrar o que o cliente perde ficando como está, como o aluguel somado no ano. Nunca urgência inventada.</li>
<li><b>Enquadramento:</b> consórcio como poupança programada sem juros, sem prometer contemplação nem valorização.</li>
<li><b>Ancoragem:</b> comparar com o que o cliente já paga, como o aluguel ou o financiamento com juros.</li>
<li><b>Prova social:</b> casos reais de clientes contemplados, só com autorização.</li></ul></section>

<section class="bloco"><h2>Quando você não sabe a resposta</h2>
<p>Não invente. Prometa o retorno com horário:</p>
<p class="fala">“Essa informação eu quero te passar com segurança. Confirmo amanhã cedo e te retorno até as 11h.”</p>
<p>O horário marcado fecha o assunto e passa autoridade.</p></section>
"""),

dict(
 id="qr-07-objecoes", etapa=2, slug="07-tecnicas-e-objecoes", titulo="Técnicas de conversa e objeções",
 resumo="As técnicas do QR para fazer o cliente falar mais e as respostas para as objeções mais comuns no consórcio.",
 tempo="15 min + role-play",
 objetivos=["Usar Band-Aid, Leão da Montanha e Boomerang.",
            "Responder caro, vou pensar, falar com a esposa, manda a simulação e mais opções.",
            "Preferir a certeza do não à dúvida do sim."],
 html="""
<section class="bloco"><h2>As técnicas de base</h2>
<div class="grade">
<div><b>Band-Aid</b>Diante de “está caro”, pause três segundos, não confronte e responda “Interessante, [nome]”.</div>
<div><b>Leão da Montanha</b>Use “interessante”, “curioso”, “diferente”. Não compromete e faz o cliente explicar.</div>
<div><b>Boomerang</b>Devolva as últimas palavras do cliente para aprofundar.</div>
<div><b>Google</b>Se a pergunta não trouxe a resposta, mude a pergunta, não o objetivo.</div></div>
<p class="fala">Boomerang: “Você está buscando uma carta de quatrocentos mil para sair do aluguel, é isso?”</p></section>

<section class="bloco"><h2>As objeções mais comuns</h2>
<table><tr><th>O cliente diz</th><th>Como responder</th></tr>
<tr><td>Está caro</td><td>Pausa e silêncio. “Interessante. Caro comparado com o quê?” Deixe o cliente explicar.</td></tr>
<tr><td>Está fora do que busco</td><td>“O que você está buscando? Com isso eu encontro a melhor opção para você.”</td></tr>
<tr><td>Vou falar com a esposa ou com o sócio</td><td>“Claro, é importante. Vamos marcar uma conversa rápida com vocês dois? Tenho quinta às 19h ou sábado às 10h.”</td></tr>
<tr><td>Vou pensar</td><td>“Claro. Te ligo dia tal, às tantas horas, para saber o que você decidiu, combinado?”</td></tr>
<tr><td>Manda a simulação</td><td>Mande, já com retorno marcado: “Te mando agora e te ligo amanhã às 10h para ver juntos.”</td></tr>
<tr><td>Quero ver mais opções</td><td>“Para eu acertar, me conta o que não te agradou nessa. Podemos falar cinco minutos hoje às 18h?”</td></tr></table></section>

<section class="bloco"><h2>Quando o cliente não aceita marcar</h2>
<p>Se o cliente não aceita nenhuma data de retorno, diga com tom firme e sem confronto:</p>
<p class="fala">“Geralmente, quando a gente não marca um retorno, é a forma educada de dizer que não é o momento. É o seu caso?”</p>
<p>Prefira a certeza do não à dúvida do sim. Um não claro libera a sua agenda; um talvez sem data ocupa o seu funil.</p></section>

<section class="bloco"><h2>Por que uma cota só</h2>
<p>Quando o cliente pede mais opções, a tentação é mandar três cartas. No Grupo Capital DF mandamos uma cota já definida. Várias opções confundem e adiam a decisão. Se a carta não serviu, descubra o motivo e ajuste a próxima.</p></section>

<section class="bloco"><h2>Role-play (em dupla, 5 minutos)</h2>
<p>O colega faz três objeções seguidas: está caro, vou pensar e manda a simulação. Responda cada uma com uma técnica e termine com uma data marcada. O colega avalia: você confrontou em algum momento? Saiu com o próximo passo?</p></section>
"""),

dict(
 id="qr-08-cadencia", etapa=3, slug="08-cadencia-e-kuota", titulo="Cadência, retomada e registro no Kuota",
 resumo="Por que cada contato precisa de um motivo novo, como retomar quem sumiu, como se despedir e como registrar tudo no Kuota.",
 tempo="15 min",
 objetivos=["Entender os princípios por trás das cadências do Kuota.",
            "Retomar o cliente que sumiu e encerrar com uma despedida educada.",
            "Cumprir as atividades-chave de todo dia no Kuota."],
 html="""
<section class="bloco"><h2>Por que insistir com método</h2>
<p>Oitenta por cento das vendas saem entre o quinto e o décimo segundo contato. Desistir no segundo contato é o erro mais caro. E insistir sem motivo é o segundo erro mais caro.</p>
<p>As cadências oficiais são as que estão no Kuota, com os textos aprovados. Os princípios abaixo explicam por que elas são assim:</p>
<ul><li>Cada mensagem traz algo novo: uma informação, uma carta real e confirmada ou uma pergunta. Nunca só “e aí, pensou?”.</li>
<li>Varie horário e canal. No funil Listas, a ligação entra quando o cliente responde, e não no primeiro dia.</li>
<li>Sempre deixe o próximo compromisso marcado, com dia e hora, dependendo de você.</li>
<li>Não administre esperança. Quem não responde ao fim da cadência sai pelo protocolo de perda.</li></ul></section>

<section class="bloco"><h2>Retomada de quem sumiu</h2>
<p class="fala">“[Nome], na última conversa você me falou [o que ele disse]. Apareceu uma carta que me lembrou de você. Te ligo às 15h para falar dela.”</p>
<p>Só use essa mensagem com carta real e confirmada.</p>
<p class="fala">Ligou no horário e não atendeu: “Liguei no horário combinado e não consegui falar. Ainda existe seu interesse em [objetivo]? Me responda para eu seguir ou encerrar minhas tentativas.”</p>
<p>Se o cliente sumiu depois da proposta, espere um ou dois dias e proponha uma conversa curta para entender o que mudou, sem cobrar.</p></section>

<section class="bloco"><h2>A despedida</h2>
<p class="fala">“Olá, [nome]. Entendo que a carta não seja prioridade para você neste momento. Tentei contato nos últimos dias, sem sucesso, e esta é minha última mensagem. Seguimos de portas abertas quando quiser retomar.”</p>
<p>Muitos clientes voltam depois da despedida, porque ninguém gosta de ser descartado. Quem não volta segue para o informativo mensal, a não ser que tenha pedido para não receber mensagens.</p></section>

<section class="bloco"><h2>As atividades-chave de todo dia</h2>
<ol><li>Responder o lead novo em até 15 minutos.</li>
<li>Atualizar as Anotações no formato da casa: situação do dia, objetivo e valor, oferta atual com uma cota, última resposta, combinados e próximo passo com data.</li>
<li>Deixar sempre uma tarefa pendente com data enquanto o cliente não chegou à próxima etapa.</li>
<li>Acompanhar todos os clientes em negociação e os da carteira. Nenhum fica sem próximo contato.</li></ol>
<p class="regra">O teste do QR para o registro: outra pessoa lê a anotação e consegue continuar o atendimento sem perguntar nada. Inclua o que foi enviado e o retorno combinado com hora.</p></section>

<section class="bloco"><h2>Antes de mandar uma proposta</h2>
<ul><li>Confirme lance, FGTS, entrada e documentos.</li>
<li>Confirme que a carta ainda está disponível. Oferecer carta já vendida é o pior erro com o cliente.</li>
<li>Troque o excesso de informação por mensagem por uma ligação marcada.</li></ul></section>
"""),

dict(
 id="qr-09-pos-venda", etapa=3, slug="09-pos-venda-e-avaliacao", titulo="Pós-venda, indicação e avaliação final",
 resumo="Como transformar o cliente que comprou bem em indicação, e uma avaliação para conferir o que você aprendeu.",
 tempo="15 min",
 objetivos=["Pedir indicação no momento certo.",
            "Manter o cliente próximo depois da venda.",
            "Conferir o aprendizado com a avaliação final."],
 html="""
<section class="bloco"><h2>A venda é o começo</h2>
<p>O cliente que comprou bem é o canal mais barato de novos clientes. O QR mostra casos de um único cliente que trouxe mais de quinze amigos.</p>
<ul><li>Peça indicação na assinatura da carta, com uma mensagem pronta de três linhas: nome e telefone. Pedir três indicações costuma render uma.</li>
<li>Faça um contato de cuidado trinta dias e um ano depois da compra.</li>
<li>Use depoimentos de clientes contemplados, com autorização, como prova social.</li>
<li>Seja transparente com todos os custos: taxa de administração, transferência e ITBI de dois por cento no DF. Omitir informação não gera venda.</li>
<li>Nunca force quem não tem condição de seguir com as parcelas.</li></ul>
<p>Quem sinaliza interesse em vender a cota vai para o Wberdan, do setor de compras, com o aviso já autorizado.</p></section>

<section class="bloco"><h2>Avaliação final</h2>
<p>Responda por escrito e depois abra cada gabarito para conferir.</p>
<details><summary>Qual é o objetivo do atendimento no funil de seis etapas?</summary><p>Marcar a ligação de análise, de preferência no mesmo dia. Não é mandar proposta.</p></details>
<details><summary>Qual a diferença entre a primeira e a segunda verdade?</summary><p>A primeira é o pedido, racional. A segunda é o porquê, emocional. A decisão acontece na segunda.</p></details>
<details><summary>Cite três frases que você não usa na abertura.</summary><p>Tudo bem? É uma boa hora? Desculpe incomodar. Também: tem um minuto? e já conhece nossa empresa?</p></details>
<details><summary>Quais são as camadas da técnica CVB e qual delas leva à decisão?</summary><p>Característica, vantagem e benefício. O benefício, ligado ao porquê do cliente, leva à decisão.</p></details>
<details><summary>Como você responde a um cliente que diz vou pensar?</summary><p>Valida e marca o retorno com dia e hora. Se ele não aceita data, pergunta com tom firme se não é o momento.</p></details>
<details><summary>Por que mandamos só uma cota por proposta?</summary><p>Porque várias opções confundem e adiam a decisão. Se a carta não serviu, descobrimos o motivo e ajustamos.</p></details>
<details><summary>Quais as quatro atividades-chave de todo dia no Kuota?</summary><p>Responder lead novo em até 15 minutos, atualizar as Anotações, deixar tarefa pendente com data e acompanhar os clientes em negociação e da carteira.</p></details>
<details><summary>O que você confirma antes de mandar uma proposta?</summary><p>Lance, FGTS, entrada, documentos e se a carta ainda está disponível.</p></details>
<p>Combine com o seu gestor a correção das respostas e um role-play final com uma ligação completa: abertura, diagnóstico, apresentação, objeção e próximo passo marcado.</p></section>
"""),
]
