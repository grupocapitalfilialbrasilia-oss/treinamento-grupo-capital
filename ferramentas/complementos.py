"""Complementos da trilha: assuntos da Universidade do Consórcio que faltavam nas 17 aulas.

Cada complemento fica logo depois da aula indicada em "apos" e não muda a numeração nem o texto das aulas.
Seguem o método da casa: projeção em vez de promessa, taxa efetiva na comparação e diagnóstico antes da proposta.
"""

COMPLEMENTOS = [
dict(
 id="comp-estudo-grupo", apos="parcela-e-lance", etapa=3, slug="complemento-estudo-de-grupo",
 titulo="Como estudar um grupo na prática",
 resumo="Do histórico de assembleias à projeção que você apresenta ao cliente, com uma conta completa de lance.",
 tempo="15 min + exercício",
 objetivos=["Montar o histórico de lances de um grupo.",
            "Transformar o histórico em três cenários de lance.",
            "Apresentar a projeção sem prometer data."],
 html="""
<section class="bloco"><h2>Por que estudar o grupo</h2>
<p>Na aula 4 você calculou quanto crédito o lance do cliente permite. Faltava uma pergunta: de onde vem o percentual de lance? Ele vem do histórico do grupo. É esse estudo que sustenta a contemplação programada.</p>
<p>O histórico mostra o que já aconteceu. Ele serve para montar uma projeção, e não para garantir a próxima assembleia.</p></section>

<section class="bloco"><h2>O que levantar em cada grupo</h2>
<table><tr><th>Informação</th><th>Para que serve</th></tr>
<tr><td>Prazo total e assembleias já realizadas</td><td>Mostra quantos meses faltam e em quanto tempo o cliente vai pagar.</td></tr>
<tr><td>Menor lance livre vencedor de cada assembleia</td><td>É a linha de corte: abaixo dela, ninguém foi contemplado por lance livre naquele mês.</td></tr>
<tr><td>Quantidade de contemplações por sorteio, lance fixo e lance livre</td><td>Mostra quanto o grupo costuma contemplar por mês.</td></tr>
<tr><td>Limite de lance embutido</td><td>Define quanto do lance sai do crédito e quanto sai do bolso.</td></tr>
<tr><td>Base de cálculo do lance</td><td>O percentual pode ser sobre o crédito ou sobre o plano. A conta muda.</td></tr>
<tr><td>Vagas e parcela atual</td><td>Grupo bom sem vaga não resolve, e prazo menor aumenta a parcela.</td></tr></table>
<p>Use de preferência os últimos 12 a 24 meses, como você viu na aula 2. Três assembleias mostram só um retrato.</p></section>

<section class="bloco"><h2>Exemplo: doze assembleias de um grupo fictício</h2>
<table><tr><th>Meses</th><th>Menor lance livre vencedor</th></tr>
<tr><td>Meses 1 a 4</td><td>62%, 58%, 65% e 60%</td></tr>
<tr><td>Meses 5 a 8</td><td>72%, 61%, 59% e 66%</td></tr>
<tr><td>Meses 9 a 12</td><td>63%, 60%, 64% e 62%</td></tr></table>
<p>O menor corte do período foi 58%, o maior foi 72% e a média foi de 62,7%.</p>
<h3>Três cenários de lance</h3>
<table><tr><th>Cenário</th><th>O que o histórico mostra</th></tr>
<tr><td>Lance de 60%</td><td>Alcançaria o corte em 4 das 12 assembleias.</td></tr>
<tr><td>Lance de 63%</td><td>Alcançaria o corte em 8 das 12 assembleias.</td></tr>
<tr><td>Lance de 66%</td><td>Alcançaria o corte em 11 das 12 assembleias.</td></tr></table>
<div class="atencao">Oito em doze descreve o passado. Não diga que o cliente tem 67% de chance. Os lances mudam conforme quem participa, e o caixa do grupo também muda.</div></section>

<section class="bloco"><h2>A conta do cliente</h2>
<p>Crédito de R$ 400 mil, lance de 63% sobre o crédito e embutido de até 30%.</p>
<div class="calc"><div class="titulo">Lance de 63% com 30% de embutido</div><ol>
<li>400.000 × 30 % = <span class="res">120.000</span> de lance embutido</li>
<li>400.000 × 33 % = <span class="res">132.000</span> de recursos próprios</li>
<li>400.000 − 120.000 = <span class="res">280.000</span> de crédito líquido para comprar</li></ol></div>
<p>Se o cliente precisa de R$ 400 mil para comprar, essa cota não atende. Mostre sempre o crédito líquido, junto com a parcela depois do lance.</p>
<p>Lance só com embutido costuma ficar abaixo do corte. Ele potencializa o lance, mas não substitui o recurso próprio. Desconfie de quem garante contemplação só com embutido.</p></section>

<section class="bloco"><h2>Combine o grupo com o cliente</h2>
<ul><li><b>Tem recurso e quer antecipar:</b> compare grupos em andamento, pelo corte e pelo crédito líquido.</li>
<li><b>Tem pouco recurso e pode esperar:</b> procure parcela confortável e muitas contemplações por sorteio e lance fixo.</li>
<li><b>Precisa comprar com data marcada:</b> volte para a carta contemplada. Histórico de lance não cumpre data.</li></ul></section>

<section class="bloco"><h2>Como apresentar</h2>
<p class="fala">“Estudei as últimas doze assembleias deste grupo. Com base nesse histórico, a projeção é de contemplação a partir do [X]º mês, com lance de [percentual]. É uma estimativa, e o plano foi montado para isso.”</p>
<p class="fala">“Se o corte subir, você prefere reforçar o lance ou esperar mais assembleias?”</p>
<p>Registre no Kuota o grupo, o período estudado, o corte menor e o maior, e a data da consulta. Refaça o estudo antes de cada assembleia em que o cliente for ofertar.</p></section>

<section class="bloco"><h2>Exercício</h2>
<details><summary>Crédito de R$ 250 mil, lance de 55% sobre o crédito e embutido de 25%. Quanto sai do bolso e quanto sobra para comprar?</summary><p>Do bolso: 250.000 × 30% = R$ 75.000. Embutido: 250.000 × 25% = R$ 62.500. Crédito líquido: R$ 187.500.</p></details>
<details><summary>O gerente do banco garantiu ao cliente contemplação só com embutido. O que você pergunta?</summary><p>Qual é o grupo, qual o prazo restante, se há vaga e qual foi o menor lance vencedor nos últimos 12 meses. Com esses dados, o cliente compara sozinho.</p></details>
</section>
"""),

dict(
 id="comp-golpe-transferencia", apos="aula-carta-contemplada", etapa=3, slug="complemento-golpe-e-transferencia",
 titulo="Carta contemplada com segurança: golpes e transferência da cota",
 resumo="Os sinais de golpe, o que conferir com a administradora e o passo a passo da transferência até a cota ficar no nome do cliente.",
 tempo="18 min",
 objetivos=["Reconhecer os sinais do golpe da carta contemplada.",
            "Conferir a cota antes de qualquer pagamento.",
            "Conduzir a transferência etapa por etapa."],
 fonte=[("Manual das administradoras (transferência de cota)", "manual-das-administradoras.html")],
 html="""
<section class="bloco"><h2>Por que isto vem antes da proposta</h2>
<p>Você já sabe calcular o custo da carta. Agora aprende a mostrar que a operação é segura. Muito cliente chega com medo, e com razão: o golpe da carta contemplada existe. A resposta é mostrar o processo, e não pedir confiança.</p>
<p>A transferência de cota é prevista no artigo 13 da Lei 11.795, com uma condição: a anuência da administradora. Sem ela, não há transferência.</p></section>

<section class="bloco"><h2>Os dois golpes mais comuns</h2>
<div class="grade">
<div><b>A carta que não existe</b>O golpista anuncia crédito alto com entrada muito baixa, recebe o dinheiro adiantado e some.</div>
<div><b>A cota que não está contemplada</b>O anúncio fala em carta contemplada, mas o contrato é de consórcio novo. O vendedor promete contemplação na primeira assembleia e só quer a adesão.</div>
</div></section>

<section class="bloco"><h2>Sinais de alerta</h2>
<ul><li>Entrada muito abaixo do que o mercado pratica.</li>
<li>Pressa para pagar hoje, antes de qualquer conferência.</li>
<li>Pagamento para conta de pessoa que não aparece no contrato.</li>
<li>Vendedor que não informa administradora, grupo e cota.</li>
<li>Promessa de transferência sem análise de crédito.</li>
<li>Contrato de adesão no lugar do termo de transferência.</li></ul></section>

<section class="bloco"><h2>O que conferir antes de pagar</h2>
<ol><li><b>A administradora existe e é autorizada.</b> Consulte no site do Banco Central.</li>
<li><b>A cota existe e está contemplada.</b> Confirme com a administradora, pelo canal oficial, e não pelo telefone que o vendedor passou.</li>
<li><b>Quem vende é o titular</b>, ou uma empresa com poderes para vender aquela cota.</li>
<li><b>O extrato bate com a oferta.</b> Compare crédito atualizado, saldo devedor, parcelas restantes, valor da parcela, mês e índice do reajuste.</li>
<li><b>A cota está em dia</b> e pode ser transferida nas regras daquela administradora.</li></ol>
<p class="regra">O extrato ajuda, mas pode ser falsificado. Quem confirma a cota é a administradora.</p></section>

<section class="bloco"><h2>A transferência, passo a passo</h2>
<table><tr><th>Etapa</th><th>O que acontece</th></tr>
<tr><td>1. Diagnóstico e escolha</td><td>Propósito, documentos e uma carta que atende o cliente.</td></tr>
<tr><td>2. Conferência da cota</td><td>Os cinco pontos acima, com a administradora.</td></tr>
<tr><td>3. Contrato particular</td><td>Registra crédito, entrada, saldo devedor, reajuste, quem paga a taxa de transferência e o que acontece se o cadastro não for aprovado.</td></tr>
<tr><td>4. Cadastro do comprador</td><td>A administradora analisa renda, documentos e restrições.</td></tr>
<tr><td>5. Termo de transferência</td><td>Emitido pela administradora. As partes assinam como ela exigir, com firma reconhecida ou assinatura eletrônica.</td></tr>
<tr><td>6. Pagamento da entrada</td><td>Na forma do contrato, para a conta que está no contrato.</td></tr>
<tr><td>7. Cota no nome do cliente</td><td>A administradora efetiva a troca de titular. Só então começa a compra do bem.</td></tr></table>
<p>O contrato particular registra o combinado entre as partes. O que transfere a cota é o termo da administradora.</p>
<h3>E o sinal?</h3>
<p>No fluxo da casa, a formalização prevê um sinal de dez por cento. Ele só é pedido depois do contrato assinado, para a conta que está no contrato, e é abatido da entrada. O contrato precisa dizer como ele volta se a administradora não aprovar o cadastro.</p></section>

<section class="bloco"><h2>Taxas e regras mudam por administradora</h2>
<table><tr><th>Administradora</th><th>Transferência de cota</th></tr>
<tr><td>Bradesco</td><td>1% do saldo devedor nos imóveis, com mínimo de R$ 750. Nos móveis, 1% do bem, com mínimo de R$ 800.</td></tr>
<tr><td>Itaú</td><td>R$ 650 por cota.</td></tr>
<tr><td>Caixa</td><td>Tarifa da tabela do site, em duas metades. A primeira não volta se o comprador for reprovado.</td></tr>
<tr><td>CNP</td><td>Tarifa da tabela do site.</td></tr>
<tr><td>Santander</td><td>Carência de um ano desde a contratação, análise do novo titular e tarifa vigente.</td></tr></table>
<p>Os valores são os do nosso Manual das administradoras (aula 3). Confira a tabela vigente antes de informar ao cliente.</p>
<p>Na nossa operação, a transferência costuma levar de 15 a 30 dias. Até a compra do bem, a média é de 90 dias. Apresente como média, porque depende dos documentos e da administradora.</p></section>

<section class="bloco"><h2>Como falar com o cliente desconfiado</h2>
<p class="fala">“Você está certo em conferir. Vou te passar administradora, grupo e cota, e você confirma direto com ela, pelo canal oficial. A transferência só acontece com a aprovação da administradora.”</p>
<p class="fala">“Antes de falar de entrada: você já recebeu outra oferta? Me conta as condições e a gente confere juntos.”</p>
<div class="atencao">Nunca peça senha, código de confirmação ou pagamento fora do contrato. Se o cliente já caiu em um golpe, oriente a guardar as provas, avisar o banco na hora, registrar boletim de ocorrência e procurar um advogado.</div></section>

<section class="bloco"><h2>Exercício</h2>
<details><summary>Carta de R$ 500 mil com entrada de R$ 40 mil, e o vendedor quer Pix hoje para segurar. O que você responde?</summary><p>Não pagar. A entrada está muito abaixo do mercado e há pressa. Peça administradora, grupo e cota, e confirme a cota no canal oficial antes de qualquer conversa sobre pagamento.</p></details>
<details><summary>O contrato particular está assinado. A cota já é do cliente?</summary><p>Ainda não. Falta a aprovação do cadastro e o termo de transferência efetivado pela administradora.</p></details>
</section>
"""),

dict(
 id="comp-giro-cgi", apos="alavancagem", etapa=3, slug="complemento-capital-de-giro-e-cgi",
 titulo="Capital de giro e crédito com garantia de imóvel",
 resumo="O que o consórcio pode e não pode fazer pelo caixa da empresa, e quando o caminho certo é o CGI.",
 tempo="15 min",
 objetivos=["Explicar por que a carta de consórcio não é capital de giro.",
            "Saber quando apresentar o CGI e quais riscos mostrar.",
            "Encaminhar a operação para validação antes de ofertar."],
 fonte=[("Manual das administradoras (crédito em espécie e partes relacionadas)", "manual-das-administradoras.html")],
 html="""
<section class="bloco"><h2>O pedido e a dor</h2>
<p>O empresário diz: “preciso de capital de giro”. Como na aula 10, isso é o pedido. A dor pode ser estoque, uma dívida cara, folha de pagamento ou um atraso de clientes. Cada dor tem um caminho, e nem sempre é nosso.</p>
<p class="fala">“Esse dinheiro é para crescer ou para cobrir um buraco? Em quanto tempo ele precisa entrar?”</p></section>

<section class="bloco"><h2>A carta de consórcio não é capital de giro</h2>
<p>O crédito do consórcio existe para comprar um bem ou um serviço, e a administradora paga direto ao vendedor. O dinheiro não passa pela conta do cliente.</p>
<p>A exceção é o crédito em espécie. Em regra, ele só sai para quem quitou todo o saldo devedor, depois de 180 dias da contemplação. Quem precisa de caixa agora não resolve com isso.</p>
<div class="atencao">Não ensine a comprar um bem da própria empresa, de sócio ou de parente para ficar com o dinheiro. Várias administradoras proíbem negócios entre partes relacionadas, e simular uma compra pode ser fraude. Dúvida nesse ponto vai para o jurídico.</div>
<h3>Onde o consórcio ajuda a empresa</h3>
<ul><li>Comprar a sede e trocar o aluguel por parcela, com planejamento.</li>
<li>Renovar frota e equipamentos sem usar o caixa de uma vez.</li>
<li>Quitar financiamento de veículo, nas administradoras que aceitam.</li></ul></section>

<section class="bloco"><h2>O que é o CGI</h2>
<p>CGI é o Crédito com Garantia de Imóvel. O cliente oferece um imóvel dele como garantia e recebe o dinheiro na conta, com uso livre. O imóvel continua com ele, mas fica alienado ao banco até a quitação.</p>
<table><tr><th>Ponto</th><th>Referência do Itaú</th></tr>
<tr><td>Quanto libera</td><td>Até 60% do valor de avaliação do imóvel</td></tr>
<tr><td>Prazo</td><td>De 12 a 240 meses</td></tr>
<tr><td>Imóveis aceitos</td><td>Residencial ou comercial, em nome do cliente e sem ônus. Terreno, imóvel rural e imóvel de terceiros não entram.</td></tr>
<tr><td>Custos além dos juros</td><td>IOF, avaliação do imóvel e registro em cartório</td></tr></table>
<p>Condições consultadas no site do Itaú em dezembro de 2026. Elas mudam, então confirme antes de cada proposta. Taxa só se informa com simulação do dia, nunca de memória.</p></section>

<section class="bloco"><h2>Faça a conta com o cliente</h2>
<p>Imóvel avaliado em R$ 800 mil. O cliente precisa de R$ 300 mil. Taxa hipotética de 1,5% ao mês, em 120 meses.</p>
<div class="calc"><div class="titulo">Calculadora comum e HP 12C</div><ol>
<li>800.000 × 60 % = <span class="res">480.000</span> de limite pela avaliação</li>
<li data-nao-ler>f REG · g END · 120 n · 1,5 i · 300000 PV · 0 FV · PMT</li>
<li>Parcela: <span class="res">R$ 5.405,56</span></li>
<li>5.405,56 × 120 = <span class="res">R$ 648.667,20</span> no total</li></ol></div>
<p>O cliente recebe R$ 300 mil e devolve mais que o dobro em dez anos. Pode valer a pena para trocar uma dívida mais cara ou para um projeto que se paga. Não vale para cobrir um prejuízo que continua todo mês.</p></section>

<section class="bloco"><h2>Qual caminho apresentar</h2>
<table><tr><th>Situação</th><th>Caminho</th></tr>
<tr><td>Precisa de dinheiro livre e tem imóvel quitado</td><td>CGI, com simulação e análise</td></tr>
<tr><td>Quer comprar um bem e pode planejar</td><td>Consórcio novo ou contemplação programada</td></tr>
<tr><td>Quer comprar um bem agora e tem entrada</td><td>Carta contemplada</td></tr>
<tr><td>Dívida que cresce e renda que não cobre a parcela</td><td>Nenhum crédito novo antes de organizar as contas</td></tr></table></section>

<section class="bloco"><h2>O risco que você precisa falar</h2>
<p class="fala">“Nesse crédito, o seu imóvel é a garantia. Se as parcelas atrasarem e não houver acordo, o banco pode retomar o imóvel. Essa parcela cabe mesmo num mês fraco?”</p>
<p>Vale a regra da aula 8: operação estruturada passa por validação técnica e jurídica antes de ser oferecida. Leve ao gestor o objetivo, o valor, a matrícula do imóvel e a renda.</p></section>

<section class="bloco"><h2>Exercício</h2>
<details><summary>O cliente quer usar a carta contemplada para pagar fornecedores. Pode?</summary><p>Não. O crédito é pago ao vendedor do bem. Investigue a necessidade e, se houver imóvel quitado, avalie o CGI com o gestor.</p></details>
<details><summary>Imóvel de R$ 500 mil e pedido de R$ 350 mil. Cabe no limite de 60%?</summary><p>Não. O limite pela avaliação seria de R$ 300 mil, ainda sujeito à análise de crédito.</p></details>
</section>
"""),

dict(
 id="comp-portabilidade", apos="tres-caminhos", etapa=4, slug="complemento-sair-do-financiamento",
 titulo="Sair do financiamento com consórcio e quando não indicar",
 resumo="Como usar a carta para quitar um financiamento, a conta que mostra se compensa e os casos em que o consórcio não é o caminho.",
 tempo="18 min",
 objetivos=["Diferenciar quitar o próprio financiamento de comprar um imóvel financiado do vendedor.",
            "Comparar as duas dívidas pela taxa efetiva e pelo total.",
            "Reconhecer quando o consórcio não serve para o cliente."],
 fonte=[("Manual das administradoras (quitação e imóvel financiado)", "manual-das-administradoras.html")],
 html="""
<section class="bloco"><h2>O nome certo da operação</h2>
<p>No dia a dia chamamos de portabilidade do financiamento para o consórcio. Tecnicamente é uma quitação: a carta paga a dívida no banco e o cliente passa a dever ao consórcio. A portabilidade de crédito do Banco Central é outra coisa, a troca de um empréstimo de um banco para outro.</p>
<div class="grade">
<div><b>Quitar o próprio financiamento</b>O cliente já tem o imóvel financiado e usa a carta para quitar a dívida.</div>
<div><b>Comprar imóvel financiado do vendedor</b>A carta quita a dívida do vendedor no banco dele e paga a diferença ao vendedor. É o interveniente quitante.</div>
</div></section>

<section class="bloco"><h2>O que cada administradora aceita</h2>
<p>Para cada uma, primeiro a quitação do próprio imóvel e depois a compra do imóvel financiado do vendedor.</p>
<table><tr><th>Administradora</th><th>Quitar o próprio imóvel</th><th>Imóvel financiado do vendedor</th></tr>
<tr><td>Bradesco</td><td>Sim. A dívida cabe na carta, a titularidade é a mesma e não usa FGTS.</td><td>Aceita.</td></tr>
<tr><td>Itaú</td><td>Sim, em nome próprio.</td><td>Aceita.</td></tr>
<tr><td>Caixa</td><td>Sim, imóvel ou terreno próprio, sem FGTS.</td><td>Aceita, com quitação total.</td></tr>
<tr><td>CNP</td><td>Sem informação no Manual. Confirme antes.</td><td>Aceita, se o crédito quitar tudo.</td></tr>
<tr><td>Santander</td><td>Sim, com análise e quitação integral.</td><td>Não há regra localizada. Confirme antes.</td></tr></table>
<p>A carta também precisa cobrir a dívida inteira. Se faltar, o cliente completa com recurso próprio.</p></section>

<section class="bloco"><h2>Três jeitos de sair</h2>
<ol><li><b>Carta contemplada:</b> quita logo depois da transferência e da análise, e exige entrada.</li>
<li><b>Consórcio novo ou contemplação programada:</b> o cliente paga o financiamento e a cota ao mesmo tempo, até contemplar. Só serve se as duas parcelas couberem no orçamento.</li>
<li><b>Vender o imóvel:</b> quita a dívida, recupera o que sobrar e recompra com outro plano.</li></ol></section>

<section class="bloco"><h2>A conta que decide</h2>
<p>Peça ao banco o saldo para quitação na data. Na quitação antecipada, o cliente tem direito à redução proporcional dos juros, então não some as parcelas para achar a dívida.</p>
<table><tr><th>Exemplo fictício</th><th>Financiamento atual</th><th>Carta contemplada</th></tr>
<tr><td>Dívida ou crédito</td><td>R$ 300.000</td><td>R$ 300.000</td></tr>
<tr><td>Entrada</td><td>Não há</td><td>R$ 120.000</td></tr>
<tr><td>Prazo e parcela</td><td>300 parcelas de R$ 3.100</td><td>180 parcelas de R$ 1.900</td></tr>
<tr><td>Total a pagar, com a entrada</td><td>R$ 930.000</td><td>R$ 462.000</td></tr>
<tr><td>Taxa efetiva</td><td>0,98% ao mês</td><td>0,81% ao mês</td></tr></table>
<div class="calc" data-nao-ler><div class="titulo">HP 12C · modo END</div><ol>
<li>Financiamento: 300 n · 300000 PV · 3100 CHS PMT · 0 FV · i = <span class="res">0,98</span></li>
<li>Carta: 180 n · 180000 PV · 1900 CHS PMT · 0 FV · i = <span class="res">0,81</span></li></ol></div>
<p>Agora ponha o reajuste. Com 5% ao ano na parcela do consórcio, o total sobe para cerca de R$ 612 mil e a taxa efetiva passa para 1,18% ao mês. O total continua menor, porque o prazo é mais curto e houve entrada, mas a taxa fica maior que a do financiamento.</p>
<p class="regra">Por isso a trilha ensina a não dizer que consórcio é sempre mais barato. Mostre o total, a taxa efetiva, o reajuste e o esforço da entrada. O financiamento também pode ter correção: olhe o contrato.</p>
<p>Some ainda a taxa de transferência, o cartório, a avaliação e os seguros. E pergunte o que o cliente faria com os R$ 120 mil se não usasse na entrada.</p></section>

<section class="bloco"><h2>Passo a passo do atendimento</h2>
<ol><li>Peça o extrato do financiamento: saldo para quitação, taxa, índice, prazo e titular.</li>
<li>Confirme no Manual se a administradora aceita aquele caso.</li>
<li>Monte a comparação da tabela, com e sem reajuste.</li>
<li>Explique que o imóvel sai da garantia do banco e entra na garantia do consórcio.</li>
<li>Oriente a continuar pagando o financiamento até a baixa.</li>
<li>Acompanhe o boleto de quitação, o termo do banco e a baixa na matrícula.</li></ol></section>

<section class="bloco"><h2>Quando não indicar o consórcio</h2>
<table><tr><th>Sinal no diagnóstico</th><th>O que fazer</th></tr>
<tr><td>A renda já está comprometida e a parcela só cabe com esforço</td><td>Não vender. Combinar uma data para rever o orçamento.</td></tr>
<tr><td>Paga aluguel e não consegue somar a parcela</td><td>Comparar com financiamento, que substitui o aluguel logo na compra.</td></tr>
<tr><td>Tem data rígida e não tem entrada</td><td>Consórcio novo não atende. Seja claro e compare as alternativas.</td></tr>
<tr><td>Precisa de dinheiro na conta</td><td>Não é consórcio. Veja o complemento de capital de giro.</td></tr>
<tr><td>Só fecha se houver garantia de data ou de lucro</td><td>Não vender com base nisso.</td></tr></table>
<p class="fala">“Pelo que você me contou, hoje o consórcio apertaria o seu orçamento. Prefiro te dizer isso agora. Vamos rever em março, quando terminar a parcela do carro?”</p>
<p>No Kuota, registre o motivo real e use Pausar, com a data de retomada. Cliente bem orientado volta e indica.</p></section>

<section class="bloco"><h2>Exercício</h2>
<details><summary>Dívida de R$ 420 mil e carta de R$ 400 mil. O que você confere primeiro?</summary><p>Se a administradora aceita e se o cliente tem os R$ 20 mil que faltam, além da entrada e dos custos. A dívida precisa ser quitada por inteiro.</p></details>
<details><summary>Cliente com renda de R$ 3 mil, aluguel de R$ 1.200 e sem reserva quer uma cota de R$ 200 mil. Você vende?</summary><p>Não agora. A parcela cheia da aula 4 seria de R$ 1.220, que somada ao aluguel leva cerca de 80% da renda.</p></details>
</section>
"""),

dict(
 id="comp-gatilhos", apos="objecoes", etapa=4, slug="complemento-gatilhos-com-verdade",
 titulo="Gatilhos de vendas com verdade",
 resumo="Os vinte gatilhos do curso da Universidade, adaptados ao nosso método: quais usar, quais pedem cuidado e quais ficam de fora.",
 tempo="15 min + role-play",
 objetivos=["Usar gatilhos apoiados em fatos, dentro do CAPITAL e do Método QR.",
            "Trocar a pressão por informação verdadeira.",
            "Saber quais frases não podem ser ditas."],
 html="""
<section class="bloco"><h2>Gatilho não substitui diagnóstico</h2>
<p>Gatilho é um jeito de apresentar uma informação que ajuda a pessoa a decidir. Ele entra depois do diagnóstico, nunca no lugar dele. Primeiro você pergunta, como nas aulas 9 e 10. Depois escolhe qual informação importa para aquele cliente.</p>
<p class="regra">Teste da verdade: eu diria isso com o cliente gravando, e consigo provar? Se a resposta for não, a frase não sai.</p></section>

<section class="bloco"><h2>Os que você pode usar todo dia</h2>
<table><tr><th>Gatilho</th><th>Como fica no nosso atendimento</th></tr>
<tr><td>Autoridade</td><td>Mostre o estudo do grupo e a conta na HP 12C.</td></tr>
<tr><td>Credibilidade</td><td>Administradora fiscalizada pelo Banco Central, contrato e canal oficial para conferir.</td></tr>
<tr><td>Prova social</td><td>Caso real de cliente, com autorização e sem prometer o mesmo resultado.</td></tr>
<tr><td>Reciprocidade</td><td>Entregue algo útil antes de pedir, como a análise da cota que ele já tem.</td></tr>
<tr><td>Personalização</td><td>Use o objetivo e as palavras do cliente na proposta.</td></tr>
<tr><td>Simplicidade</td><td>Uma ideia por vez, sem sigla e sem jargão.</td></tr>
<tr><td>Racionalização</td><td>Números que justificam a decisão: total, taxa efetiva e parcela com reajuste.</td></tr>
<tr><td>Emoção</td><td>O motivo por trás da compra, que o cliente contou no diagnóstico.</td></tr>
<tr><td>Desejo de conquista</td><td>O patrimônio que ele quer construir, em etapas.</td></tr>
<tr><td>Antecipação do benefício</td><td>A visão de futuro do Método QR: “imagine que você já está escolhendo o imóvel”.</td></tr>
<tr><td>Novidade</td><td>Um grupo, uma regra ou uma carta que realmente chegou agora.</td></tr>
<tr><td>Exclusividade</td><td>Um plano feito para o caso dele. Não diga que é condição secreta.</td></tr>
<tr><td>Compromisso</td><td>Combine um próximo passo pequeno, com dia e hora.</td></tr>
<tr><td>Facilidade de pagamento</td><td>Parcela que cabe, mostrando também a parcela cheia.</td></tr></table></section>

<section class="bloco"><h2>Os que pedem cuidado</h2>
<table><tr><th>Gatilho</th><th>Só use assim</th></tr>
<tr><td>Escassez</td><td>Quando for fato e puder ser conferido: “esta carta é uma só, e hoje ela está disponível”.</td></tr>
<tr><td>Urgência</td><td>Quando houver data real: a assembleia, a validade da proposta ou o mês do reajuste.</td></tr>
<tr><td>Benefício imediato</td><td>O planejamento começa hoje. O crédito depende de contemplação, análise e documentos.</td></tr>
<tr><td>Prova de resultados</td><td>Mostre o caso com a conta inteira e diga que é um exemplo, não uma previsão.</td></tr></table></section>

<section class="bloco"><h2>Os que ficam de fora</h2>
<ul><li><b>Garantia de investimento.</b> Consórcio não tem retorno garantido. Troque por segurança do processo: contrato, administradora e regras claras.</li>
<li><b>Efeito manada.</b> “Todo mundo está comprando” não é motivo para o cliente comprar. Troque por um caso parecido com o dele.</li></ul></section>

<section class="bloco"><h2>Troque a frase</h2>
<table><tr><th>Não diga</th><th>Diga</th></tr>
<tr><td>“É a última vaga, feche agora.”</td><td>“A assembleia é na quinta-feira. Para participar dela, a contratação precisa sair até terça. Quer ver se faz sentido?”</td></tr>
<tr><td>“Você vai contemplar em três meses.”</td><td>“Com base no estudo do histórico do grupo, a projeção é de contemplação a partir do [X]º mês. É uma estimativa.”</td></tr>
<tr><td>“É investimento garantido.”</td><td>“É uma estratégia de compra planejada. Vamos olhar também o cenário em que demora mais.”</td></tr>
<tr><td>“Todo empresário está fazendo.”</td><td>“Atendi uma empresa com uma situação parecida. Posso te mostrar como ficou a conta?”</td></tr></table></section>

<section class="bloco"><h2>Role-play (em dupla, 5 minutos)</h2>
<p>O cliente gostou da proposta, mas está em dúvida. Use três gatilhos da primeira tabela e nenhum da lista que fica de fora. O colega anota cada frase e aplica o teste da verdade. No fim, responda: alguma frase soou como pressão?</p></section>

<section class="bloco"><h2>Confira se aprendeu</h2>
<details><summary>O cliente pergunta se a carta ainda vai estar disponível amanhã. O que você responde?</summary><p>A verdade: que a carta está disponível agora, que pode ser vendida a qualquer momento e que você confirma no estoque antes de avançar.</p></details>
<details><summary>Qual gatilho usar com um cliente analítico?</summary><p>Racionalização e autoridade: a conta completa, as premissas e o contrato.</p></details>
</section>
"""),

dict(
 id="comp-compra-segura", apos="cadencias-scripts", etapa=5, slug="complemento-compra-segura-do-imovel",
 titulo="Compra segura do imóvel: da contemplação à matrícula",
 resumo="Documentos e certidões para o cliente usar o crédito sem susto, e o que muda no imóvel sem escritura.",
 tempo="15 min",
 objetivos=["Orientar o cliente contemplado antes de ele escolher o imóvel.",
            "Saber para que serve cada certidão.",
            "Identificar o imóvel que a administradora não vai aceitar."],
 fonte=[("Manual das administradoras (motivos de recusa e garantias)", "manual-das-administradoras.html")],
 html="""
<section class="bloco"><h2>Onde isto entra no atendimento</h2>
<p>No pós-venda, depois da contemplação, o cliente vai escolher o imóvel. É aí que a compra trava. Um imóvel com problema na matrícula atrasa ou impede o pagamento, mesmo com o crédito aprovado.</p>
<p class="regra">Oriente o cliente a não pagar sinal ao vendedor do imóvel antes de conferir a matrícula e as regras da administradora.</p></section>

<section class="bloco"><h2>Escritura não é registro</h2>
<p>A escritura é feita no cartório de notas e formaliza o negócio. O dono é quem está no registro, na matrícula do cartório de registro de imóveis. Por isso a primeira conferência é sempre a matrícula atualizada, com a certidão de ônus.</p></section>

<section class="bloco"><h2>O que conferir</h2>
<table><tr><th>Documento</th><th>O que ele mostra</th></tr>
<tr><td>Matrícula atualizada e certidão de ônus</td><td>Quem é o dono e se há penhora, alienação ou outra restrição.</td></tr>
<tr><td>Certidão da Secretaria de Fazenda</td><td>Débitos de IPTU e outros tributos locais.</td></tr>
<tr><td>Declaração do condomínio</td><td>Taxas em atraso. Essa dívida acompanha o imóvel e passa para o comprador.</td></tr>
<tr><td>Certidão da Receita Federal</td><td>Débitos do vendedor com a União.</td></tr>
<tr><td>Certidão trabalhista, no site do TST</td><td>Dívidas trabalhistas do vendedor já reconhecidas.</td></tr>
<tr><td>Certidões da Justiça Federal e do TJDFT</td><td>Processos contra o vendedor que podem atingir o imóvel.</td></tr></table>
<p>Vendedor de outro estado: peça também as certidões de lá. Vendedor empresário: veja também as da empresa.</p>
<p>Desde 2015, a lei protege mais o comprador de boa-fé que confia na matrícula, e nem toda certidão é obrigatória para a escritura. Conferir continua sendo prudente, e a administradora pode exigir a lista dela.</p></section>

<section class="bloco"><h2>O que a administradora costuma recusar</h2>
<ul><li>Imóvel sem matrícula ou com construção não averbada.</li>
<li>Fração ideal ou matrículas não unificadas.</li>
<li>Compra de cônjuge, parente ou empresa da própria pessoa, conforme a administradora.</li>
<li>Obra feita antes da contemplação.</li></ul>
<p>Confira a regra no Manual das administradoras (aula 3) antes de o cliente assinar qualquer compromisso com o vendedor.</p></section>

<section class="bloco"><h2>Imóvel sem escritura: atenção redobrada</h2>
<p>No Distrito Federal é comum a venda por cessão de direitos, em áreas ainda não regularizadas. A cessão transfere direitos entre as partes, mas não é a propriedade registrada.</p>
<ul><li>Peça a cadeia dominial, que é a sequência de todas as cessões desde a origem. Se faltar um elo, não siga.</li>
<li>Prefira a cessão feita em cartório à particular.</li>
<li>Diga com clareza que sempre sobra risco, mesmo com todos os cuidados.</li>
<li>Em regra, esse imóvel não serve para usar a carta, porque não pode ficar em garantia.</li></ul>
<div class="atencao">Você orienta e organiza, mas não dá parecer jurídico. Caso com penhora, inventário, cessão ou processo vai para o jurídico ou para um advogado.</div></section>

<section class="bloco"><h2>Imóvel comercial</h2>
<p>Para a empresa que paga aluguel, comece pela implicação do Método QR: quanto ela pagou de aluguel nos últimos cinco anos? Depois confira se o uso permitido no local serve para a atividade, se a administradora aceita imóvel comercial naquela carta e se a parcela cabe num mês fraco. O FGTS não entra na compra de imóvel comercial.</p></section>

<section class="bloco"><h2>O nosso papel</h2>
<p>O Grupo Capital DF também é imobiliária. Quando o cliente contemplado ainda não tem imóvel, convide para a nossa carteira. Quando ele já escolheu, ofereça a conferência dos documentos.</p>
<p class="fala">“Parabéns pela contemplação! Antes de fechar com o vendedor, me manda a matrícula atualizada. Eu confiro com você se a administradora aceita, e você só paga o sinal depois disso.”</p>
<p>Custos para o cliente reservar: ITBI, escritura quando houver, registro e avaliação. Várias administradoras permitem usar até 10% do crédito para essas despesas. Confirme na regra da cota.</p></section>

<section class="bloco"><h2>Exercício</h2>
<details><summary>O vendedor mostrou a escritura, mas ela não foi registrada. O que falta conferir?</summary><p>A matrícula atualizada. O dono é quem está no registro, e a escritura sem registro não basta.</p></details>
<details><summary>Lote em condomínio irregular, só com cessão de direitos. O cliente pode usar a carta?</summary><p>Em regra não, porque falta matrícula para ficar em garantia. Confirme com a administradora e ajude o cliente a buscar um imóvel regularizado.</p></details>
</section>
"""),
]
