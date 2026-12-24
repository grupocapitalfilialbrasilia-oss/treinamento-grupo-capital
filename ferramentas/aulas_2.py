# Conteúdo das aulas, etapas 4 e 5.
from aulas_kuota import AULAS_KUOTA

AULAS_2 = [
dict(
 id="metodo-capital", etapa=4, slug="09-metodo-capital", titulo="Método CAPITAL: a conversa consultiva",
 resumo="Do primeiro “alô” ao próximo passo: como conduzir a conversa e fazer o diagnóstico antes de falar de produto.",
 tempo="25 min + role-play",
 objetivos=["Conduzir a conversa pelas sete etapas do CAPITAL.",
            "Fazer o diagnóstico SPIN e a qualificação financeira.",
            "Adaptar a comunicação ao perfil do cliente."],
 fonte=[("Método CAPITAL de comunicação comercial", "originais/metodo-capital.pdf")],
 html="""
<section class="bloco"><h2>Antes de vender o produto, conquiste o direito de continuar a conversa</h2>
<ul><li><b>Volume não é conversão.</b> Mais ligações não resolvem uma abordagem sem relevância.</li>
<li><b>Produto não é objetivo.</b> O cliente busca imóvel, patrimônio ou crédito, não uma cota.</li>
<li><b>Interesse antes da oferta.</b> A primeira conversa conquista abertura e entende o contexto.</li>
<li><b>Próximo passo.</b> Toda conversa termina com um avanço combinado ou uma pausa respeitosa.</li></ul></section>

<section class="bloco"><h2>As sete etapas</h2>
<table><tr><th>Letra</th><th>Etapa</th><th>O que fazer</th></tr>
<tr><td>C</td><td>Conectar</td><td>Identifique-se e peça abertura.</td></tr>
<tr><td>A</td><td>Atrair</td><td>Mostre relevância para o perfil.</td></tr>
<tr><td>P</td><td>Provocar</td><td>Faça uma pergunta que gere reflexão.</td></tr>
<tr><td>I</td><td>Investigar</td><td>Entenda objetivo, prazo e orçamento (diagnóstico SPIN, abaixo).</td></tr>
<tr><td>T</td><td>Transformar</td><td>Amplie a percepção com informação, sem prometer.</td></tr>
<tr><td>A</td><td>Apresentar</td><td>Compare estratégias adequadas (aula 11).</td></tr>
<tr><td>L</td><td>Levar à ação</td><td>Convide, combine data e canal, registre no Kuota. Sem interesse, encerre sem insistir.</td></tr></table></section>

<section class="bloco"><h2>Os primeiros 30 segundos</h2>
<p class="fala">Abertura padrão: “[Nome], aqui é [consultor], do Grupo Capital DF. Você nos procurou sobre [interesse]. O que você pretende realizar com esse planejamento?”</p>
<p class="fala">Lead de anúncio: “Vi seu interesse em consórcio imobiliário. Você busca comprar um imóvel ou planejar patrimônio?”</p>
<p class="fala">Cliente da carteira: “Como estão seus planos depois da contemplação? Existe algum novo projeto?”</p>
<p class="fala">Empresa: “Trabalhamos com alternativas de crédito. Sua empresa tem algum projeto de expansão ou aquisição?”</p></section>

<section class="bloco"><h2>Diagnóstico SPIN</h2>
<table><tr><th>Tipo</th><th>Pergunta</th></tr>
<tr><td>Situação</td><td>Qual é seu objetivo e em quanto tempo pretende realizá-lo?</td></tr>
<tr><td>Problema</td><td>O que tem dificultado esse projeto até agora?</td></tr>
<tr><td>Implicação</td><td>Se não resolver, qual o impacto no seu prazo ou orçamento?</td></tr>
<tr><td>Necessidade</td><td>O que uma alternativa adequada precisaria oferecer?</td></tr></table>
<h3>Qualificação financeira</h3>
<p>Interesse não é capacidade. Antes de propor, registre: objetivo e valor, parcela total que cabe com segurança, recursos para entrada ou lance (preservando a reserva), FGTS elegível, prazo, quem decide junto e o que o cliente já sabe de consórcio. A última pergunta é a mais importante: “Se a contemplação demorar ou a parcela aumentar, como você manteria o plano?”</p>
<p class="fala">Feche o diagnóstico devolvendo em uma frase: “Seu objetivo é [objetivo], com crédito de [valor], parcela de até [valor] e prazo de [prazo]. Entendi certo?”</p>
<p>O diagnóstico P-A-G-G-F do Método JP3 (Propósito, Administradora, Grupo, Gestão e Faturamento) continua daqui: com o diagnóstico feito, você escolhe administradora e grupo.</p></section>

<section class="bloco"><h2>Comunicação por perfil</h2>
<div class="grade">
<div><b>Objetivo</b>Seja direto: números, opções e próximos passos.</div>
<div><b>Expressivo</b>Use exemplos e visão de futuro, com fatos.</div>
<div><b>Cauteloso</b>Explique etapas, acompanhamento e riscos.</div>
<div><b>Analítico</b>Mostre contratos, premissas e comparações.</div></div>
<p>Adapte-se aos sinais da conversa; não rotule o cliente.</p></section>

<section class="bloco"><h2>Role-play (em dupla, 5 minutos)</h2>
<p>Cliente quer um imóvel de R$ 500 mil, mas não disse prazo nem orçamento. Conduza a conversa sem começar pela parcela. No fim, registre objetivo, prazo, recursos, limite mensal e próximo passo. Pergunte ao colega: você se sentiu compreendido? A proposta veio cedo demais?</p></section>
"""),

dict(
 id="metodo-qr", etapa=4, slug="10-metodo-qr", titulo="Método QR: perguntas que vendem e disciplina de contato",
 resumo="Como transformar o pedido do cliente na dor real, levar à decisão com perguntas e conduzir cada contato com horário afirmado e próximo passo.",
 tempo="20 min + role-play",
 objetivos=["Separar o pedido do cliente (a carta) da dor que está por trás dele.",
            "Usar implicação e visão de futuro para o cliente pedir para avançar.",
            "Aplicar as regras de contato do QR em toda ligação e mensagem."],
 html="""
<section class="bloco"><h2>Onde o QR entra no que você já aprendeu</h2>
<p>Na aula anterior você aprendeu a conduzir a conversa pelo CAPITAL e a diagnosticar com o SPIN. O Método QR não troca nada disso. Ele acrescenta duas coisas: a profundidade das perguntas, para chegar ao motivo real do cliente, e a disciplina de contato, para que nenhuma conversa termine solta.</p>
<p>A ideia central do QR é simples: <b>vender é a arte de perguntar</b>. O cliente não procura um consórcio. Ele procura sair do aluguel, fugir do juro do banco ou multiplicar patrimônio. O consórcio é o remédio, e as perguntas descobrem a dor.</p>
<table><tr><th>SPIN (aula 9)</th><th>O que o QR acrescenta</th></tr>
<tr><td>Situação</td><td>Rápido e objetivo: leia o Kuota antes de ligar e pergunte só o que falta.</td></tr>
<tr><td>Problema</td><td>Vá do pedido à dor: o que o cliente perde hoje por não ter o crédito.</td></tr>
<tr><td>Implicação</td><td>Mostre em números o custo de não fazer nada.</td></tr>
<tr><td>Necessidade</td><td>Leve o cliente a se imaginar com o crédito na mão e a pedir o próximo passo.</td></tr></table></section>

<section class="bloco"><h2>Pedido não é dor</h2>
<p>Quem pede uma carta de crédito não quer a carta. Quer parar de pagar aluguel, não pagar juro ao banco, ter segurança para a família. A pergunta de dor deixa isso claro, e nessa hora você ainda não oferece a carta.</p>
<p class="fala">“O que te fez procurar um crédito agora, e não no ano passado?”</p>
<p class="fala">“O que mais te incomoda em pagar aluguel hoje?”</p>
<p class="fala">“Depender da aprovação do banco já te atrapalhou alguma vez?”</p>
<p class="fala">“Ter o dinheiro parado na poupança te deixa tranquilo ou te incomoda?”</p>
<div class="caixa"><h3>Exemplo</h3><p>O cliente pede uma carta de R$ 300 mil. Você pergunta por quê. Ele conta que paga R$ 2.500 de aluguel e que o filho vai nascer. O pedido é “quero um imóvel”. A dor é “não tenho um lugar que seja nosso para criar meu filho”. É sobre a dor que a estratégia vai ser apresentada.</p></div></section>

<section class="bloco"><h2>Implicação: o custo de não agir, em números</h2>
<p>Implicação cria senso de urgência sem pressionar. Use a calculadora na frente do cliente, com os números que ele mesmo deu.</p>
<div class="calc"><div class="titulo">Aluguel de R$ 2.500 por mais 3 anos</div><ol><li>2.500 × 36 meses = <span class="res">R$ 90.000</span> pagos sem ficar com nada</li></ol></div>
<p class="fala">“Se continuar no aluguel por mais três anos, você terá pago noventa mil reais e não terá nada seu. Faz sentido para você?”</p>
<p class="fala">“No financiamento você paga juro ao banco todo mês. Quanto desse dinheiro poderia ficar com você?”</p>
<p class="fala">“Sem estudo do grupo, a contemplação fica por conta do sorteio. Isso combina com o seu prazo?”</p>
<p>É aqui que entra o estudo do grupo e do lance (aula 4): o cliente enxerga por que a estratégia importa.</p></section>

<section class="bloco"><h2>Visão de futuro: o cliente pede para avançar</h2>
<p>Agora o cliente sai da dor e vai para o benefício. Retome as palavras dele e use verbos como imagine, pense, visualize. Você conduz, mas é o cliente que pede para seguir.</p>
<p class="fala">“Imagine que você já foi contemplado e está escolhendo o imóvel. O que muda na rotina da sua família?”</p>
<p class="fala">“Com a parcela do consórcio no lugar do aluguel, o que você faria com a diferença?”</p>
<p class="fala">“Faz sentido a gente seguir para o estudo do grupo e a contratação da cota?”</p>
<p>Ao falar de prazo, siga a regra da casa: <b>“Com base no estudo do histórico do grupo, a projeção é de contemplação a partir do [X]º mês. É uma estimativa, e o plano foi montado para isso.”</b></p>
<h3>A nota de zero a dez, com duas perguntas a mais</h3>
<p>Na apresentação (aula 11) você vai perguntar “De zero a dez, quanto essa estratégia atende ao seu objetivo?”. O QR completa com duas perguntas, e a resposta da última é a objeção real:</p>
<ol><li>“Por que essa nota, e não uma abaixo?” (o cliente diz o que gostou)</li>
<li>“O que precisaria acontecer para subir dois pontos?” (o cliente diz o que trava)</li></ol></section>

<section class="bloco"><h2>As regras de contato do QR</h2>
<table><tr><th>Regra</th><th>Por quê</th></tr>
<tr><td>Ligue antes do WhatsApp. A mensagem entra depois de uma ligação não atendida.</td><td>Quem escreve primeiro entrega o controle da conversa.</td></tr>
<tr><td>Nada de áudio no primeiro contato.</td><td>Áudio pede uma intimidade que ainda não existe.</td></tr>
<tr><td>Afirme o horário: “Te ligo amanhã às 10h”, “Nossa reunião fica quinta às 15h”.</td><td>Quem marca o horário conduz a negociação.</td></tr>
<tr><td>Não peça permissão: nada de “tudo bem?”, “pode falar?” ou “desculpa incomodar”.</td><td>Pergunta de permissão devolve o controle ao cliente.</td></tr>
<tr><td>Não mande simulação nem proposta antes do diagnóstico.</td><td>Número sem propósito vira comparação de parcela com o banco.</td></tr></table>
<p>No CAPITAL, o “Conectar” é feito assim: você se apresenta e abre com uma pergunta sobre o objetivo do cliente, não com um pedido de licença.</p>
<p class="fala">“[Nome], aqui é [consultor], do Grupo Capital DF. Você pediu uma simulação de [crédito] pelo [canal]. Estou te ligando porque por telefone a gente resolve em três minutos o que por mensagem leva três dias. Me conta: hoje você quer comprar, investir ou sair do aluguel?”</p>
<p class="fala">Fechamento: “Com o que você me falou, já sei qual estratégia montar. Nossa reunião fica [dia] às [hora]. Vou te mostrar duas opções de grupo e a gente elimina a que não serve. Traga [quem decide junto].”</p></section>

<section class="bloco"><h2>Autoavaliação de 10 segundos</h2>
<p>Depois de cada diagnóstico, responda para você mesmo:</p>
<ul><li>Descobri por que a busca começou agora?</li>
<li>Entendi o propósito, os recursos para o lance e a parcela possível?</li>
<li>Sei o prazo e quem decide junto?</li>
<li>Evitei mandar simulação antes de diagnosticar?</li>
<li>Fechei o próximo passo com dia e hora que eu afirmei?</li>
<li>Registrei a anotação no Kuota e criei a próxima atividade?</li></ul>
<p>Se três respostas forem “não”, não houve atendimento, só uma conversa.</p></section>

<section class="bloco"><h2>Role-play (em dupla, 5 minutos)</h2>
<p>O cliente diz: “Quero uma carta de R$ 400 mil, me manda a simulação.” Não mande. Faça duas perguntas de dor, uma de implicação com a calculadora e uma de visão de futuro, e feche com a reunião em horário afirmado. O colega avalia: você pediu permissão em algum momento? Chegou à dor real? O cliente pediu para avançar?</p></section>
"""),

dict(
 id="tres-caminhos", etapa=4, slug="11-tres-caminhos-e-a-proposta", titulo="Três caminhos e a apresentação da proposta",
 resumo="Como escolher entre carta contemplada, contemplação programada e consórcio novo, e como apresentar.",
 tempo="20 min",
 objetivos=["Escolher o caminho certo a partir do diagnóstico.",
            "Apresentar a proposta em sete passos e confirmar a compreensão.",
            "Conferir o checklist antes de fechar."],
 fonte=[("Formação comercial Grupo Capital DF", "originais/formacao-grupo-capital.pdf"),
        ("Plano operacional do consultor (seções 07 e 12)", "originais/plano-operacional.pdf")],
 html="""
<section class="bloco"><h2>Do diagnóstico ao caminho</h2>
<table><tr><th>O cliente precisa de</th><th>Caminho</th><th>O que conferir</th></tr>
<tr><td>Comprar em prazo curto e definido</td><td>Carta contemplada</td><td>Titularidade, saldo, entrada, transferência e análise. Se não houver carta que atenda, registre.</td></tr>
<tr><td>Antecipar com lance, com alguma flexibilidade</td><td>Contemplação programada</td><td>Grupo em andamento, regras e histórico de lance, recursos e crédito líquido.</td></tr>
<tr><td>Planejar a médio ou longo prazo</td><td>Consórcio novo</td><td>Parcela cheia, reajustes e capacidade de espera.</td></tr>
<tr><td>Construir patrimônio ou renda</td><td>Uma ou mais cotas (aula 8)</td><td>Orçamento total e cenário sem renda.</td></tr></table>
<p>Quitação de financiamento: verifique se o financiamento é elegível, titularidade, saldo e aprovação, e compare custo total, tempo e reajustes. Não afirme que consórcio é sempre mais barato que financiamento.</p></section>

<section class="bloco"><h2>Apresentação em sete passos</h2>
<ol><li>Recapitule o objetivo e o orçamento.</li><li>Explique por que essa alternativa foi escolhida.</li><li>Mostre crédito, parcelas, prazo e custos.</li><li>Explique a contemplação e o lance.</li><li>Mostre os cenários e o que muda depois.</li><li>Confirme que o cliente entendeu.</li><li>Combine o próximo passo.</li></ol>
<p class="fala">“Com suas palavras, como você entendeu a contemplação, a mudança das parcelas e o compromisso total desse plano?”</p>
<p class="fala">“De zero a dez, quanto essa estratégia atende ao seu objetivo? O que precisa ajustar para você decidir com segurança?”</p></section>

<section class="bloco"><h2>O que vai na proposta</h2>
<p>Administradora, data e validade, crédito, prazo, taxa de administração, fundo de reserva e seguro (se houver), reajuste, regra de parcela reduzida, lance e crédito líquido, e as condições de uso ou transferência. Tudo conferido na documentação vigente.</p></section>

<section class="bloco"><h2>Checklist antes de fechar</h2>
<div class="grade">
<div><b>Produto</b>Contrato, crédito líquido, prazo, taxa, índice, parcela cheia e lance.</div>
<div><b>Cliente</b>Capacidade de pagamento, finalidade, urgência e documentação.</div>
<div><b>Segurança</b>Sem promessa de data ou lucro; pagamento só por canais validados.</div></div></section>

<section class="bloco"><h2>Exercício</h2>
<details><summary>Cliente precisa comprar um imóvel de R$ 500 mil em 60 dias e tem R$ 150 mil. Qual caminho?</summary><p>Carta contemplada, comparando com financiamento. Grupo novo não atende o prazo. Confira crédito líquido, entrada, transferência e capacidade de pagamento.</p></details>
<details><summary>Classifique: “quero comprar daqui a uns três anos, sem pressa, e tenho pouco guardado”.</summary><p>Consórcio novo (planejamento), com parcela que caiba cheia e simulação de reajuste.</p></details>
</section>
"""),

dict(
 id="objecoes", etapa=4, slug="12-objecoes", titulo="Objeções: escutar antes de responder",
 resumo="O método para tratar qualquer objeção e as respostas validadas para as quinze mais comuns.",
 tempo="20 min + role-play",
 objetivos=["Aplicar reconhecer, investigar, esclarecer e confirmar.",
            "Responder às objeções mais comuns sem prometer."],
 fonte=[("Formação comercial (seção 08)", "originais/formacao-grupo-capital.pdf"),
        ("Método CAPITAL", "originais/metodo-capital.pdf"),
        ("Plano operacional (seção 13)", "originais/plano-operacional.pdf")],
 html="""
<section class="bloco"><h2>O método</h2>
<ol><li><b>Reconhecer:</b> “Entendo.”</li><li><b>Investigar:</b> “O que mais preocupa: prazo, custo ou segurança?”</li><li><b>Esclarecer:</b> responda com fatos, condições e limites.</li><li><b>Confirmar:</b> faça uma pergunta de avanço ou combine o próximo passo.</li></ol>
<p>Não interrompa o cliente e não pressione.</p></section>

<section class="bloco"><h2>Banco de objeções</h2>
<table><tr><th>O cliente diz</th><th>Você responde e pergunta</th></tr>
<tr><td>“Não tenho interesse.”</td><td>“Entendo. É porque não tem um projeto agora ou porque o consórcio não faz sentido para você?”</td></tr>
<tr><td>“Quando vou ser contemplado?”</td><td>“Com base no estudo do histórico do grupo, a projeção é de contemplação a partir do Xº mês. É uma estimativa, e o plano foi montado para isso. Seu projeto tem uma data rígida?”</td></tr>
<tr><td>“Consórcio demora.”</td><td>“Há estratégias com histórico de lance e cartas já contempladas. Qual prazo você precisa cumprir?”</td></tr>
<tr><td>“Garante em três meses?”</td><td>“Em grupo novo, quem define é a assembleia. Podemos estudar lance e cenários, ou uma carta contemplada. Quanto você tem para lance?”</td></tr>
<tr><td>“A parcela está alta.”</td><td>“Qual valor mensal seria confortável? Podemos rever o crédito e o número de cotas, olhando também os reajustes.”</td></tr>
<tr><td>“Não tenho entrada.”</td><td>“Há planos sem grande aporte e, quando permitido, lance embutido, que reduz o crédito líquido. Qual parcela cheia cabe no seu orçamento?”</td></tr>
<tr><td>“A parcela é fixa?”</td><td>“Ela é atualizada conforme o índice do contrato. Vamos simular um cenário com reajuste?”</td></tr>
<tr><td>“Financiamento é melhor.”</td><td>“Depende da urgência e do custo total. Sua prioridade é prazo ou custo? Vamos comparar com a taxa efetiva.” (aulas 5 e 6)</td></tr>
<tr><td>“Prefiro meu gerente.” / “Em outro lugar está mais barato.”</td><td>“Podemos comparar crédito, prazo, taxa total e reajustes lado a lado. Qual proposta você recebeu?”</td></tr>
<tr><td>“Posso usar FGTS?”</td><td>“Depende da finalidade, da modalidade e da administradora. É para moradia própria?”</td></tr>
<tr><td>“Vou receber dinheiro na conta?”</td><td>“Em regra o crédito é usado na finalidade contratada. Qual uso você pretende dar a ele?”</td></tr>
<tr><td>“Quero contemplar e revender com lucro.”</td><td>“A cessão é possível com anuência da administradora, mas preço e comprador não são garantidos. Você mantém as parcelas se não vender?”</td></tr>
<tr><td>“O aluguel paga a parcela.”</td><td>“Pode ajudar, mas há vacância e despesas. Qual reserva você tem para meses sem renda?”</td></tr>
<tr><td>“Se desistir, recebo tudo agora?”</td><td>“Não necessariamente; a restituição segue a lei e o contrato. Vamos avaliar sua capacidade antes de contratar?”</td></tr>
<tr><td>“Vou falar com meu cônjuge ou sócio.”</td><td>“O que essa pessoa precisa entender para decidir? Podemos marcar uma conversa com vocês dois.”</td></tr>
<tr><td>“Vou pensar.”</td><td>“Claro. O ponto é valor, prazo, funcionamento ou confiança? Qual data faz sentido para retomarmos?”</td></tr></table>
<div class="atencao">Objeção que aparece em três atendimentos na semana vai para a revisão do time, com a pergunta usada, a resposta e a fonte. Nunca transforme argumento em garantia de contemplação ou de retorno.</div></section>

<section class="bloco"><h2>Role-play</h2>
<p>Dois minutos por objeção, em dupla. O colega avalia: a resposta foi precisa? Você escutou antes de responder? Terminou com uma pergunta?</p></section>
"""),

dict(
 id="rotina-funil", etapa=5, slug="13-rotina-funil-e-kuota", titulo="Rotina, funil e registro no Kuota",
 resumo="O relógio do dia, as oito etapas do funil, o que registrar no Kuota e como acompanhar seus números.",
 tempo="20 min",
 objetivos=["Organizar o dia em blocos.",
            "Mover o lead pelas etapas certas do funil.",
            "Registrar tudo no Kuota e criar sempre a próxima atividade."],
 fonte=[("Plano operacional do consultor (seções 01 a 05, 14)", "originais/plano-operacional.pdf"),
        ("Método CAPITAL (indicadores e treino diário)", "originais/metodo-capital.pdf")],
 html="""
<section class="bloco"><h2>O relógio do dia</h2>
<table><tr><th>Horário</th><th>Atividade</th><th>Entrega</th></tr>
<tr><td>8h30–8h45</td><td>Reunião de abertura</td><td>Placar de ontem e três prioridades</td></tr>
<tr><td>8h45–10h</td><td>Prospecção e leads novos</td><td>Tentativas registradas</td></tr>
<tr><td>10h–12h</td><td>Diagnósticos e reuniões</td><td>Próximo passo definido</td></tr>
<tr><td>12h–12h15</td><td>Varredura do Kuota</td><td>Nenhum lead ativo sem atividade</td></tr>
<tr><td>14h–15h</td><td>Retornos e reativações</td><td>Agendas confirmadas</td></tr>
<tr><td>15h–17h30</td><td>Propostas e parceiros</td><td>Propostas explicadas</td></tr>
<tr><td>17h30–17h50</td><td>Mapa de objeções</td><td>Três casos travados com encaminhamento</td></tr>
<tr><td>17h50–18h</td><td>Fechamento do Kuota</td><td>Etapas e atividades atualizadas</td></tr></table>
<p>Lead novo tem prioridade o dia todo. Treine 30 minutos por dia: 5 de técnica, 10 de role-play, 5 de objeções, 5 ouvindo um atendimento e 5 de feedback.</p></section>

<section class="bloco"><h2>Regras de execução</h2>
<ul><li>Primeira tentativa humana em até cinco minutos.</li>
<li>Todo lead ativo tem responsável, etapa e próxima atividade com data e hora no Kuota.</li>
<li>Depois de cada contato, registre a anotação no Kuota e crie a próxima atividade.</li>
<li>Toda reunião termina com um próximo passo combinado.</li>
<li>Falta de resposta é status de contato, não conclusão sobre o cliente.</li></ul></section>

<section class="bloco"><h2>O funil</h2>
<table><tr><th>Etapa</th><th>Avança quando</th></tr>
<tr><td>1. Lead recebido</td><td>Tentativa humana registrada (até 5 min)</td></tr>
<tr><td>2. Contato realizado</td><td>Conversa iniciada e objetivo preliminar identificado</td></tr>
<tr><td>3. Diagnóstico concluído</td><td>Objetivo, crédito, parcela, recursos, prazo e decisores registrados</td></tr>
<tr><td>4. Reunião agendada</td><td>Data, hora, canal e participantes confirmados (no ato, na véspera e 2h antes)</td></tr>
<tr><td>5. Estratégia apresentada</td><td>Cliente entendeu custos e condições</td></tr>
<tr><td>6. Em decisão</td><td>Pendência concreta com responsável e prazo</td></tr>
<tr><td>7. Contratação</td><td>Formalização e primeiro pagamento confirmados</td></tr>
<tr><td>8. Pós-venda</td><td>Orientação entregue e acompanhamento atribuído</td></tr></table>
<p>Simulação enviada não é apresentação feita. Promessa verbal não é contratação.</p>
<h3>Motivo de perda ou pausa</h3>
<p>Use motivos específicos: parcela incompatível mesmo após ajuste, prazo certo que a solução não atende, sem recursos, escolheu concorrente, análise não aprovada, desistência, pedido de não contato. Projeto adiado tem motivo e data de retomada (no Kuota: Pausa e perda, Pausar).</p></section>

<section class="bloco"><h2>Seus números</h2>
<table><tr><th>Indicador</th><th>Dia</th><th>Mês (20 dias)</th></tr>
<tr><td>Tentativas de contato</td><td>40</td><td>800</td></tr>
<tr><td>Conversas efetivas</td><td>8</td><td>160</td></tr>
<tr><td>Diagnósticos completos</td><td>4</td><td>80</td></tr>
<tr><td>Reuniões agendadas</td><td>2</td><td>40</td></tr>
<tr><td>Estratégias apresentadas</td><td>1</td><td>20</td></tr></table>
<p>As conversões são hipóteses de planejamento, recalibradas pelo gestor depois de dez dias úteis. Mantenha até dez oportunidades prioritárias, escolhidas pela aderência e pelo avanço real, não só pelo valor.</p></section>
"""),

*AULAS_KUOTA,

dict(
 id="cadencias-scripts", etapa=5, slug="16-cadencias-e-scripts", titulo="Cadências e scripts de WhatsApp",
 resumo="O que mandar em cada dia para lead novo, base antiga, atendimento travado e quem não atende.",
 tempo="20 min",
 objetivos=["Seguir a cadência D0 a D+14 do lead novo.",
            "Usar os scripts para quem não atende.",
            "Fazer o pós-venda e trabalhar com parceiros."],
 fonte=[("Plano operacional do consultor (seções 09 a 16)", "originais/plano-operacional.pdf"),
        ("Scripts para clientes que não atendem", "originais/scripts-nao-atendem.pdf")],
 html="""
<section class="bloco"><h2>Lead novo: D0 a D+14</h2>
<table><tr><th>Quando</th><th>Ação e mensagem</th></tr>
<tr><td>D0</td><td>Ligação. Se não atender: “[Nome], aqui é [consultor], do Grupo Capital DF. Recebi seu interesse em [tema] e tentei falar com você. Qual é seu principal objetivo hoje: adquirir um bem ou construir patrimônio?”</td></tr>
<tr><td>D+2</td><td>Ligação em outro horário: “Você nos procurou sobre [tema]. Qual valor de crédito você busca e quanto pretende destinar por mês?”</td></tr>
<tr><td>D+5</td><td>Mensagem: “Seu planejamento é para uma compra em prazo definido ou para construir patrimônio nos próximos anos? Isso muda a estratégia que vou avaliar.”</td></tr>
<tr><td>D+9</td><td>Ligação com convite: “Podemos organizar seu objetivo, orçamento e prazo em 15 minutos. Tenho [horário 1] ou [horário 2].”</td></tr>
<tr><td>D+14</td><td>Encerramento: “Não conseguimos conversar até aqui. Vou encerrar as tentativas por agora. Quando quiser retomar, estou à disposição.”</td></tr></table>
<p>Respondeu? Pare a cadência e siga o próximo passo combinado. Sem resposta no fim: registre “sem contato após cadência”.</p></section>

<section class="bloco"><h2>Scripts para quem não atende</h2>
<h3>Leads do tráfego</h3>
<p class="fala">1. “[Nome], bom dia! Recebi seu interesse no anúncio sobre consórcio e tentei falar com você. Quero entender seu objetivo para apresentar as possibilidades mais adequadas ao seu momento. Quando puder, me chama por aqui.”</p>
<p class="fala">2. “Estou entrando em contato sobre a estratégia de consórcio que você viu no nosso anúncio. Liguei mais cedo, mas não consegui falar. Posso retornar hoje às [horário]?”</p>
<p class="fala">3. “Posso te ligar hoje às [horário] para conversarmos sobre o consórcio que despertou seu interesse? Assim entendo o que você busca e esclareço suas dúvidas.”</p>
<p class="fala">Despedida: “Tentamos conversar sobre seu interesse em consórcio, mas ainda não conseguimos. Talvez este não seja o melhor momento. Vou pausar as tentativas e, quando quiser retomar, estarei à disposição. Obrigado!”</p>
<h3>Clientes já contemplados</h3>
<p class="fala">1. “Tentei falar com você para saber como foi sua experiência depois da contemplação e entender seus próximos planos. Também trabalhamos com estratégias para usar um novo consórcio na construção de patrimônio.”</p>
<p class="fala">2. “Como você já teve experiência com consórcio, queria entender se uma nova contratação faria sentido, para outro bem ou uma estratégia patrimonial. Posso retornar hoje às [horário]?”</p>
<p class="fala">3. “Posso te ligar hoje às [horário] para entender seus próximos planos depois da contemplação?”</p>
<p>Personalize nome e horário. Respondeu? Interrompa a sequência e conduza o atendimento.</p></section>

<section class="bloco"><h2>Outras cadências</h2>
<table><tr><th>Situação</th><th>Sequência</th><th>Mensagem-chave</th></tr>
<tr><td>Base antiga</td><td>D0, D+3, D+7, D+14</td><td>“Na nossa conversa, você pretendia [objetivo]. O que avançou nesse projeto?”</td></tr>
<tr><td>Diagnóstico travado</td><td>D0, D+2, D+5, D+9</td><td>“Para concluir sua análise faltou [informação]. Como está esse ponto?”</td></tr>
<tr><td>Depois da proposta</td><td>Mesmo dia, D+2, D+5, D+9</td><td>Resumo escrito no mesmo dia; depois trate a objeção específica.</td></tr>
<tr><td>Não compareceu</td><td>Mesmo dia</td><td>“Tínhamos nossa conversa às [horário]. Houve algum imprevisto ou seu planejamento mudou?”</td></tr></table>
<div class="atencao">Não use escassez nem resultados de contemplação inventados para conseguir resposta. Respeite pedido de pausa.</div></section>

<section class="bloco"><h2>Pós-venda e indicações</h2>
<ul><li>Até 2 dias úteis: canais oficiais, contrato, parcelas e calendário.</li>
<li>Depois da primeira assembleia: tirar dúvidas sobre o resultado.</li>
<li>Todo mês: pendências, planejamento de lance e mudanças de objetivo.</li>
<li>Na contemplação: análise, documentos e uso do crédito.</li></ul>
<p>Peça indicação depois de uma experiência boa, com autorização para a abordagem. Nunca peça pagamento fora dos canais oficiais.</p></section>

<section class="bloco"><h2>Parceiros corretores</h2>
<p class="fala">“[Nome], aqui é [consultor], do Grupo Capital DF. Trabalhamos com consórcios e cartas contempladas. Quando um cliente seu trava por entrada, parcela ou planejamento, podemos avaliar juntos se existe uma alternativa. Como vocês tratam esses casos hoje?”</p></section>
"""),

dict(
 id="avaliacao", etapa=5, slug="17-avaliacao-final", titulo="Avaliação final",
 resumo="Estudos de caso, quiz, as 25 perguntas e o resumo de 5 minutos que fecham sua integração.",
 tempo="60 min",
 objetivos=["Resolver dois estudos de caso com cálculo.",
            "Responder o quiz de fixação.",
            "Entregar as 25 perguntas e o resumo ou áudio de 5 minutos."],
 fonte=[("Formação comercial (seção 10)", "originais/formacao-grupo-capital.pdf"),
        ("Integração do consultor (avaliação)", "originais/integracao-consultor.pdf")],
 html="""
<section class="bloco"><h2>Estudo de caso 1: urgência</h2>
<p>Imóvel de R$ 500 mil, precisa comprar em 60 dias, tem R$ 150 mil. Compare carta contemplada, financiamento e grupo em andamento, conferindo crédito líquido, entrada, transferência, prazo e capacidade de pagamento.</p>
<details><summary>Gabarito</summary><p>Não oferecer grupo novo. Comparar as alternativas com disponibilidade real, começando pela carta contemplada.</p></details></section>

<section class="bloco"><h2>Estudo de caso 2: lance</h2>
<p>Cliente com R$ 100 mil próprios, grupo com referência de lance de 40%. Calcule o crédito estimado e explique o limite da previsão em 60 segundos.</p>
<details><summary>Gabarito</summary><p>R$ 250 mil, se o percentual incidir sobre o crédito. Explicar com a regra da casa: projeção baseada no histórico do grupo, uma estimativa para a qual o plano foi montado.</p></details></section>

<section class="bloco"><h2>Estudo de caso 3: custo da carta</h2>
<p>Carta de R$ 250 mil, entrada de R$ 75 mil, 120 parcelas de R$ 2.100. Calcule crédito líquido, custo total em %, média simples ao mês e taxa efetiva.</p>
<details><summary>Gabarito</summary><p>Crédito líquido R$ 175.000. Total das parcelas R$ 252.000. Custo R$ 77.000, ou 44,00%. Média simples 0,37% a.m. (4,40% a.a.). Taxa efetiva na HP 12C: 120 n, 175000 PV, 2100 CHS PMT, 0 FV, i = 0,65% a.m. (8,03% a.a.).</p></details></section>

<section class="bloco"><h2>Quiz de fixação</h2>
<details><summary>1. O que é contemplação?</summary><p>A atribuição do crédito à cota, por sorteio ou lance.</p></details>
<details><summary>2. O que compõe a parcela?</summary><p>Fundo comum, taxa de administração e demais itens do contrato (fundo de reserva e seguro, quando houver).</p></details>
<details><summary>3. Qual o efeito do lance embutido?</summary><p>Reduz o crédito disponível para comprar.</p></details>
<details><summary>4. Pode garantir data de contemplação?</summary><p>Não. Fala-se em projeção pelo histórico do grupo, como estimativa.</p></details>
<details><summary>5. Quem aprova a transferência de cota?</summary><p>A administradora.</p></details>
<details><summary>6. O que validar antes de usar FGTS?</summary><p>Finalidade, elegibilidade, modalidade e regras vigentes da administradora.</p></details>
<details><summary>7. Qual taxa usar para comparar com financiamento?</summary><p>A taxa efetiva (HP 12C), não a média simples.</p></details>
<details><summary>8. O que fazer depois de cada contato com o cliente?</summary><p>Registrar a anotação no Kuota e criar a próxima atividade.</p></details>
<details><summary>9. Cliente pediu para falar só daqui a dois meses. O que você faz no Kuota?</summary><p>Pausa o lead, com a data de retomada e o motivo. Não marca perda.</p></details>
<details><summary>10. O que falta conferir quando a ficha de contratação aparece como preenchida?</summary><p>Se os dados batem com o documento e se as fotos estão legíveis.</p></details>
<details><summary>11. O que acontece com a comissão de uma venda registrada sem vendedor?</summary><p>Ela não é gerada. Selecione o seu nome antes de registrar.</p></details></section>

<section class="bloco"><h2>Entrega final</h2>
<ol><li>Escreva no mínimo 25 perguntas sobre os produtos, com as respostas.</li>
<li>Escreva um resumo de 100 linhas ou grave um áudio de 5 minutos explicando o que aprendeu.</li>
<li>Faça 3 simulações completas para clientes fictícios e apresente uma ao gestor.</li>
<li>Entregue suas dúvidas e sugestões anotadas desde o primeiro dia.</li></ol>
<p>Nota sugerida: técnica 30%, cálculos 25%, diagnóstico 20%, objeções 15% e ética 10%. Mínimo de 80%.</p>
<p class="regra">Com disciplina, com consistência, com resultado, com propósito. O que faz um grande corretor são os hábitos de sucesso.</p></section>
"""),
]
