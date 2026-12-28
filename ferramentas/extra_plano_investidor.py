PLANO_INVESTIDOR = dict(
 id="plano-investidor", etapa=3, slug="extra-plano-investidor",
 titulo="Plano Investidor: entender, preencher e apresentar",
 resumo="Como usar a planilha do Plano Investidor, da ideia da carta contemplada até a conversa com o cliente.",
 tempo="1 hora + exercício",
 objetivos=["Explicar em um minuto como a carta contemplada divide o capital do cliente.",
            "Preencher os oito campos da planilha e perceber quando um número está errado.",
            "Conduzir a apresentação em seis passos, mostrando também os riscos."],
 html="""
<section class="bloco"><h2>A ideia central</h2>
<p>Imagine um cliente com R$ 1 milhão. Ele pode seguir dois caminhos.</p>
<div class="grade"><div><b>Compra à vista</b>O cliente fica com o imóvel e o aluguel, mas o dinheiro inteiro fica imobilizado. Para usar de novo, precisa vender.</div>
<div><b>Carta contemplada</b>Ele paga R$ 500 mil de entrada e compra o mesmo imóvel. Os outros R$ 500 mil ficam aplicados, ou pagam a entrada de um segundo imóvel. Em troca, assume 148 parcelas.</div></div>
<div class="regra"><p>A ideia é usar parte do dinheiro para controlar o imóvel inteiro, com o aluguel ajudando a pagar a parcela. É uma dívida longa, e o cliente precisa ouvir isso de você.</p></div></section>

<section class="bloco"><h2>Cinco termos para dominar</h2>
<table><tr><th>Termo</th><th>O que significa</th></tr>
<tr><td>Carta contemplada</td><td>Cota de consórcio com o crédito já liberado por sorteio ou lance. No exemplo, R$ 1 milhão.</td></tr>
<tr><td>Entrada</td><td>O que o cliente paga para assumir a cota: R$ 500 mil.</td></tr>
<tr><td>Crédito líquido</td><td>A carta menos a entrada. É o dinheiro novo que entra na compra: R$ 500 mil.</td></tr>
<tr><td>Saldo a pagar</td><td>As parcelas que faltam, antes dos reajustes: 148 parcelas de R$ 4.729,98.</td></tr>
<tr><td>Reajuste</td><td>A correção anual do saldo. Com 4,29% ao ano, o total das parcelas sobe de cerca de R$ 700 mil para R$ 898 mil.</td></tr></table>
<p>A transferência da cota depende de análise de crédito e da aprovação da administradora. Até lá, nada está garantido ao comprador.</p></section>

<section class="bloco"><h2>Quando a estratégia compensa</h2>
<p>O plano ganha quando o imóvel rende mais do que a carta custa.</p>
<ul><li>O imóvel rende cerca de 12,9% ao ano: 7,18% de valorização mais 5,76% de aluguel, antes de vacância, impostos e despesas.</li>
<li>A carta custa cerca de 10% ao ano, em juros compostos e com o reajuste.</li>
<li>A reserva aplicada rende 9,78% ao ano, a Selic média usada na planilha.</li></ul>
<div class="atencao"><p>Se o imóvel valorizar só 4,29% ao ano, ele rende perto de 10%, e a vantagem praticamente some. Por isso, toda apresentação precisa de um teste.</p></div></section>

<section class="bloco"><h2>Os oito campos que você preenche</h2>
<p>Antes de tudo, abra o menu Arquivo e faça uma cópia da planilha, com o nome do cliente. Nunca preencha o original.</p>
<table><tr><th>Célula</th><th>Campo</th><th>De onde vem</th></tr>
<tr><td>B2</td><td>Capital do cliente</td><td>Do diagnóstico</td></tr>
<tr><td>B10</td><td>Prazo restante</td><td>Da proposta da carta</td></tr>
<tr><td>B11</td><td>Parcela inicial</td><td>Da proposta da carta</td></tr>
<tr><td>B14</td><td>Reajuste do saldo</td><td>Do índice do contrato</td></tr>
<tr><td>F12</td><td>Selic de referência</td><td>Do Banco Central</td></tr>
<tr><td>F13</td><td>Aluguel ao mês, em porcentagem</td><td>Do aluguel real dividido pelo valor do imóvel</td></tr>
<tr><td>F14</td><td>Reajuste do aluguel</td><td>Do índice do contrato de locação</td></tr>
<tr><td>F15</td><td>Valorização do imóvel</td><td>Do FipeZAP, com fonte e período</td></tr></table>
<p>O resto são fórmulas. Se digitar por cima de uma, desfaça na hora.</p></section>

<section class="bloco"><h2>Quatro armadilhas que a planilha não avisa</h2>
<ul><li>Mudou o capital? Mude também a parcela. A carta e o aluguel se ajustam sozinhos, mas a parcela, em B11, continua a antiga.</li>
<li>A entrada está travada em 50%. Se a proposta for diferente, digite o valor real em B8 e não use o cenário 2C.</li>
<li>Mês negativo não é descontado. Se a parcela passar do aluguel, os cenários ignoram o que o cliente tira do bolso.</li>
<li>A carta é sempre igual ao capital. Se forem diferentes, fale com o estrategista antes de mostrar.</li></ul>
<div class="regra"><p>Confira primeiro a célula D61. Ela mostra quanto sobra ou falta no primeiro mês.</p></div></section>

<section class="bloco"><h2>Parcela e aluguel, mês a mês</h2>
<div class="calc"><div class="titulo">Primeiro mês do exemplo</div><ol>
<li>4.800,00 − 4.729,98 = <span class="res">70,02</span> de sobra</li>
<li>Com 20% do aluguel perdido em vacância e despesas, faltam <span class="res">889,98</span></li></ol></div>
<p>A folga começa pequena. Ela cresce porque a planilha supõe aluguel subindo 7,25% ao ano e parcela subindo 4,29%.</p></section>

<section class="bloco"><h2>Os cinco cenários</h2>
<table><tr><th>Cenário</th><th>O que o cliente faz</th><th>Patrimônio projetado em 148 meses</th></tr>
<tr><td>Cenário 1</td><td>Compra à vista e guarda os aluguéis</td><td>R$ 3,44 milhões</td></tr>
<tr><td>Cenário 2</td><td>Compra um imóvel com a carta e aplica a outra metade</td><td>R$ 3,71 milhões</td></tr>
<tr><td>Cenário 2B</td><td>Igual ao 2, mas reinveste os juros todo mês</td><td>R$ 4,21 milhões</td></tr>
<tr><td>Cenário 2C</td><td>Compra dois imóveis, com duas cartas e duas parcelas</td><td>R$ 5,26 milhões</td></tr>
<tr><td>Cenário 3</td><td>Deixa tudo aplicado à Selic</td><td>R$ 3,16 milhões</td></tr></table>
<p>São projeções brutas. Não incluem impostos, vacância, condomínio, manutenção, ITBI nem cartório.</p></section>

<section class="bloco"><h2>Como citar os números</h2>
<ul><li>O custo de 6,46% ao ano que aparece na planilha é um rateio simples. Em juros compostos, com reajuste, fica perto de 10% ao ano.</li>
<li>Se a compra à vista também reinvestir os aluguéis, ela chega a R$ 4,23 milhões e empata com o cenário 2B. A vantagem do 2B é manter metade do capital disponível.</li>
<li>O texto do cenário 2B fala em 180 meses, mas a conta usa 148.</li>
<li>A valorização de 7,18% vem de 12 meses do FipeZAP em Brasília. É uma premissa, não uma previsão.</li></ul>
<div class="regra"><p>Cite só o Resumo comparativo e diga sempre: projetado e bruto.</p></div></section>

<section class="bloco"><h2>O teste antes de apresentar</h2>
<p>Digite 4,29% em F14 e em F15, e veja o resumo mudar. O cenário 2C cai de R$ 5,26 milhões para R$ 3,40 milhões. A Selic continua em R$ 3,16 milhões.</p>
<p>Se, além disso, 10% do aluguel se perder, o 2C fica em R$ 3,08 milhões, abaixo da Selic. Essa última conta foi feita à parte, porque a planilha ignora os meses negativos.</p>
<p class="fala">“Num mercado bom, os dois imóveis abrem vantagem. Num mercado fraco, o resultado fica perto da renda fixa, com mais trabalho e menos liquidez.”</p></section>

<section class="bloco"><h2>A apresentação em seis passos</h2>
<table><tr><th>Passo</th><th>O que fazer</th></tr>
<tr><td>1. Diagnosticar</td><td>Entenda o objetivo, o capital, a renda e o prazo do cliente. Cinco minutos.</td></tr>
<tr><td>2. Conceituar</td><td>Mostre no papel os dois caminhos para R$ 1 milhão. Três minutos.</td></tr>
<tr><td>3. Preencher</td><td>Digite os dados dele, com ele olhando. Cinco minutos.</td></tr>
<tr><td>4. Comparar</td><td>Abra só o resumo e explique um cenário por vez. Cinco minutos.</td></tr>
<tr><td>5. Testar</td><td>Piore as premissas e fale de vacância e reserva. Quatro minutos.</td></tr>
<tr><td>6. Encaminhar</td><td>Combine um próximo passo, com data marcada. Três minutos.</td></tr></table>
<p>Nunca comece pela planilha. Quem abre com R$ 5,26 milhões na tela passa a reunião defendendo um número.</p></section>

<section class="bloco"><h2>Perguntas do diagnóstico</h2>
<ul><li>O que você quer daqui a 12 anos: renda, patrimônio ou uso próprio?</li>
<li>Quanto desse dinheiro você pode precisar nos próximos dois anos?</li>
<li>Se o imóvel ficar três meses vazio, de onde sai a parcela?</li>
<li>Seu nome e sua renda passam em análise de crédito?</li></ul>
<div class="atencao"><p>A estratégia não combina com quem pode precisar do dinheiro logo, não aceita dívida longa ou depende do aluguel para pagar a parcela. Diga isso ao cliente.</p></div></section>

<section class="bloco"><h2>Falas para a reunião</h2>
<p class="fala">Para conceituar: “Hoje você compraria um imóvel e ficaria sem o dinheiro. Quero mostrar como comprar o mesmo imóvel usando metade e assumindo uma parcela.”</p>
<p class="fala">Para testar: “Agora vamos piorar as premissas. Se o imóvel subir só 4,29% ao ano, o resultado fica assim. Você continua confortável?”</p>
<p class="fala">Para encaminhar: “O próximo passo é a pré-análise do seu cadastro. Te mando a lista de documentos hoje e te ligo na quinta às 10h.”</p></section>

<section class="bloco"><h2>As objeções mais prováveis</h2>
<table><tr><th>O cliente diz</th><th>Você responde</th></tr>
<tr><td>“Prefiro comprar à vista.”</td><td>“Faz sentido se você não quer dívida. A diferença é que todo o dinheiro fica no imóvel. Quanto ele rende hoje?”</td></tr>
<tr><td>“As taxas são altas.”</td><td>“Consórcio não cobra juros, mas tem taxa e reajuste. O custo projetado fica perto de 10% ao ano. Quer comparar com um financiamento?”</td></tr>
<tr><td>“E se ficar vazio?”</td><td>“A parcela continua. Por isso reservamos alguns meses antes de fechar. Quantos meses te deixariam tranquilo?”</td></tr>
<tr><td>“Deixo na Selic, é mais seguro.”</td><td>“É mais líquido e dá menos trabalho. O imóvel só compensa se render acima do custo da carta.”</td></tr>
<tr><td>“E se eu parar de pagar?”</td><td>“O imóvel é a garantia da dívida, e o atraso pode levar à perda dele. A parcela cabe sem contar com o aluguel?”</td></tr></table></section>

<section class="bloco"><h2>A ressalva que vai junto com a planilha</h2>
<p class="fala">“Os resultados são simulações, não garantia de retorno. Não incluem impostos, vacância nem despesas, e podem variar com a administradora, o crédito aprovado e o mercado.”</p></section>

<section class="bloco"><h2>Pratique na planilha</h2>
<p>Esta é uma réplica da planilha, com os mesmos dados e as mesmas contas. Digite só nas células amarelas. O resto se recalcula na hora, e nada do que você fizer aqui altera a planilha original.</p>
<div class="planilha" id="planilha-pi" data-nao-ler>
<div class="folhas"><table>
<tr><td class="cel">B2</td><td class="rotulo">Capital do cliente</td><td class="amarela"><input data-campo="B2" aria-label="B2: Capital do cliente" inputmode="decimal" autocomplete="off"></td></tr>
<tr><td class="cel">B7</td><td class="rotulo">Carta de crédito</td><td data-saida="B7"></td></tr>
<tr><td class="cel">B8</td><td class="rotulo">Entrada (50%)</td><td data-saida="B8"></td></tr>
<tr><td class="cel">B9</td><td class="rotulo">Crédito líquido</td><td data-saida="B9"></td></tr>
<tr><td class="cel">B10</td><td class="rotulo">Prazo restante (meses)</td><td class="amarela"><input data-campo="B10" aria-label="B10: Prazo restante (meses)" inputmode="decimal" autocomplete="off"></td></tr>
<tr><td class="cel">B11</td><td class="rotulo">Parcela inicial</td><td class="amarela"><input data-campo="B11" aria-label="B11: Parcela inicial" inputmode="decimal" autocomplete="off"></td></tr>
<tr><td class="cel">B12</td><td class="rotulo">Saldo a pagar, sem reajuste</td><td data-saida="B12"></td></tr>
<tr><td class="cel">B13</td><td class="rotulo">Aluguel inicial</td><td data-saida="B13"></td></tr>
<tr><td class="cel">B14</td><td class="rotulo">Reajuste anual do saldo</td><td class="amarela"><input data-campo="B14" aria-label="B14: Reajuste anual do saldo" inputmode="decimal" autocomplete="off"></td></tr>
</table><table>
<tr><td class="cel">F12</td><td class="rotulo">Selic anual</td><td class="amarela"><input data-campo="F12" aria-label="F12: Selic anual" inputmode="decimal" autocomplete="off"></td></tr>
<tr><td class="cel">F13</td><td class="rotulo">Aluguel ao mês</td><td class="amarela"><input data-campo="F13" aria-label="F13: Aluguel ao mês" inputmode="decimal" autocomplete="off"></td></tr>
<tr><td class="cel">F14</td><td class="rotulo">Reajuste anual do aluguel</td><td class="amarela"><input data-campo="F14" aria-label="F14: Reajuste anual do aluguel" inputmode="decimal" autocomplete="off"></td></tr>
<tr><td class="cel">F15</td><td class="rotulo">Valorização anual do imóvel</td><td class="amarela"><input data-campo="F15" aria-label="F15: Valorização anual do imóvel" inputmode="decimal" autocomplete="off"></td></tr>
<tr><td class="cel">B23</td><td class="rotulo">Imóvel no fim do prazo</td><td data-saida="B23"></td></tr>
<tr><td class="cel">B46</td><td class="rotulo">Total das parcelas, com reajuste</td><td data-saida="B46"></td></tr>
<tr><td class="cel">D61</td><td class="rotulo">Aluguel menos parcela, 1º mês</td><td data-saida="D61"></td></tr>
</table></div>
<div id="pi-aviso" class="regra" role="status"></div>
<table><tr><th>Resumo comparativo</th><th>Patrimônio final</th><th>Renda bruta mensal</th></tr>
<tr><td class="rotulo"><b>1 · Compra à vista</b></td><td><span class="cel-mini">B303</span><span data-saida="B303"></span></td><td><span class="cel-mini">B304</span><span data-saida="B304"></span></td></tr>
<tr><td class="rotulo"><b>2 · Imóvel e aplicação</b></td><td><span class="cel-mini">C303</span><span data-saida="C303"></span></td><td><span class="cel-mini">C304</span><span data-saida="C304"></span></td></tr>
<tr><td class="rotulo"><b>2B · Reinvestindo</b></td><td><span class="cel-mini">D303</span><span data-saida="D303"></span></td><td><span class="cel-mini">D304</span><span data-saida="D304"></span></td></tr>
<tr><td class="rotulo"><b>2C · Dois imóveis</b></td><td><span class="cel-mini">E303</span><span data-saida="E303"></span></td><td><span class="cel-mini">E304</span><span data-saida="E304"></span></td></tr>
<tr><td class="rotulo"><b>3 · Tudo na Selic</b></td><td><span class="cel-mini">F303</span><span data-saida="F303"></span></td><td><span class="cel-mini">F304</span><span data-saida="F304"></span></td></tr>
</table>
<div class="pratica"><button type="button" id="pi-teste">Testar com 4,29%</button><button type="button" id="pi-restaurar">Restaurar valores</button></div>
<p style="font-size:14px;margin-bottom:0">Valores projetados e brutos, sem impostos, vacância nem despesas.</p>
</div>
<p>Faça três testes. Mude só o capital e veja o aviso sobre a parcela. Depois restaure os valores e aperte o botão Testar com 4,29%. Por último, baixe o aluguel e observe a célula D61.</p></section>

<section class="bloco"><h2>Exercício: cliente com R$ 600 mil</h2>
<p>É um caso fictício. A proposta é uma carta de R$ 600 mil, com entrada de 50% e 148 parcelas de R$ 2.837,99. Mantenha as taxas da planilha e responda antes de abrir cada resposta.</p>
<p>Preencha a planilha acima com os dados dele, escreva os dois resultados e aperte Conferir.</p>
<div class="caixa" data-nao-ler><div class="pratica">
<label>Sobra do primeiro mês (D61)<input id="pi-r1" inputmode="decimal" autocomplete="off" placeholder="Ex.: 100,00"></label>
<label>Patrimônio do cenário 2C (E303)<input id="pi-r2" inputmode="decimal" autocomplete="off" placeholder="Ex.: 1.000.000,00"></label>
<button type="button" class="principal" id="pi-conferir">Conferir</button><button type="button" id="pi-preencher">Preencher para mim</button></div>
<p id="pi-resposta" role="status" style="margin-bottom:0"></p></div>
<details><summary>Quais células você alterou?</summary><p>B2 = 600.000 e B11 = 2.837,99.</p></details>
<details><summary>Quanto sobra do aluguel no primeiro mês?</summary><p>R$ 42,01, na célula D61. Se apareceu −R$ 1.849,98, você esqueceu de trocar a parcela. O cenário 2C ainda mostraria R$ 2,82 milhões, como se estivesse tudo certo.</p></details>
<details><summary>Qual é o patrimônio projetado em cada cenário?</summary><p>Cenário 1: R$ 2,07 milhões. Cenário 2: R$ 2,22 milhões. Cenário 2B: R$ 2,53 milhões. Cenário 2C: R$ 3,16 milhões. Cenário 3: R$ 1,90 milhão.</p></details>
<details><summary>Com 4,29% em F14 e F15, quanto vale o cenário 2C?</summary><p>R$ 2,04 milhões.</p></details>
<details><summary>Que reserva você sugeriria antes de ele fechar?</summary><p>Como ponto de partida, três parcelas: R$ 8.513,97 por imóvel. Ajuste ao perfil do cliente e lembre do condomínio e do IPTU.</p></details></section>

<section class="bloco"><h2>Antes de enviar ao cliente</h2>
<ul><li>Capital, prazo e parcela batem com a proposta.</li>
<li>A sobra do primeiro mês é positiva, ou a falta foi explicada.</li>
<li>O teste a 4,29% foi mostrado.</li>
<li>É uma cópia com o nome do cliente, e a ressalva está na mensagem.</li></ul>
<p>Uma boa apresentação termina com o cliente sabendo o que pode ganhar, o que pode dar errado e qual é o próximo passo.</p></section>
<script src="../assets/plano-investidor.js" defer></script>
""")
