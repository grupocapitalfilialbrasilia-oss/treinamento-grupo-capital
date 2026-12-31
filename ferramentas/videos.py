"""Vídeos do canal do Grupo Capital DF usados na Universidade do Consórcio, por página da trilha.

Aparecem no rodapé, fora da narração. Cada item: (título, id no YouTube, minutos, observação ou "").
A observação avisa quando a fala do vídeo é diferente da regra da trilha: vale a trilha.
Vídeos que contrariam o método ficaram de fora (lista no fim).
"""

VIDEOS = {
    "fundamentos": [
        ("O que é consórcio?", "c1lLfirU1qY", 3, "O vídeo chama o consórcio de investimento mais seguro. Com o cliente, fale em compra planejada, sem prometer retorno."),
        ("Mitos e verdades no consórcio", "_F9eQ48NG7M", 4, "Para comparar com financiamento, use a taxa efetiva (aula 5)."),
    ],
    "manual-administradoras": [
        ("Como identificar a seriedade das administradoras de consórcio", "DW-2JoRirPw", 7, ""),
    ],
    "parcela-e-lance": [
        ("Tipos de lance no consórcio", "y2d8uynZ0hk", 3, ""),
        ("Mensalidade no consórcio", "Fd6s4_ZS13M", 4, "O vídeo diz que o consórcio sai sempre mais barato. Na trilha, isso só se afirma depois da conta."),
    ],
    "comp-estudo-grupo": [
        ("Contemplação programada: contemplado na 1ª assembleia", "9zxDrQLTSkg", 8, "Mostra a consulta na tela. O vídeo olha de 3 a 6 assembleias; aqui usamos de 12 a 24 meses e falamos em projeção, nunca em certeza."),
        ("Método da contemplação programada", "96hLYjoHvFY", 3, "O caso contado é um exemplo real, não uma garantia para outros grupos."),
        ("Verdades que ninguém te conta sobre o lance embutido", "GwUcZXOMS3g", 3, ""),
    ],
    "custo-carta": [
        ("Coisas que você precisa saber sobre a carta contemplada", "OiJk-jxOXCE", 4, "O vídeo diz que o custo não chega à metade dos juros do financiamento. Faça a conta com a taxa efetiva antes de afirmar."),
    ],
    "comp-golpe-transferencia": [
        ("Golpe da carta contemplada: saiba como não cair", "p4Z5ONHZCqY", 5, ""),
        ("Passo a passo para adquirir uma carta contemplada", "QKq0glZMk8g", 7, ""),
    ],
    "alavancagem": [
        ("Aumento de patrimônio com consórcio, existe?", "DzQEXi00cMU", 3, "O vídeo considera o prédio sempre alugado. Refaça a conta com vacância, despesas e reajuste, como nesta aula."),
    ],
    "comp-giro-cgi": [
        ("Posso usar o crédito de um consórcio como capital de giro?", "8yeWXSIMleE", 1, ""),
    ],
    "tres-caminhos": [
        ("Consórcio ou carta contemplada: qual a melhor opção para comprar um imóvel?", "z_1_G0UXmxA", 4, "O vídeo fala em previsão do sorteio. Sorteio não se prevê: apresente só a projeção pelo histórico."),
    ],
    "comp-portabilidade": [
        ("Use o consórcio como interveniente quitante", "AYr4a7jjyvA", 5, "O vídeo diz que o consórcio é muito mais barato e que dá para prever o sorteio. Na trilha, compare pela taxa efetiva e fale em projeção."),
        ("Como eliminar os juros do financiamento imobiliário", "vZhEQXFuK4I", 3, "Os três caminhos do vídeo são os desta aula. A decisão depende da conta e do orçamento de cada cliente."),
        ("Vale a pena fazer consórcio?", "1tw9Fs3UMis", 7, "Explica quando o consórcio não serve para o cliente."),
    ],
    "comp-compra-segura": [
        ("Passo a passo para comprar um imóvel regularizado", "-d3Kcccw45Q", 7, ""),
        ("Muito cuidado ao comprar um imóvel não regularizado", "JI71KVDXwtk", 5, ""),
        ("Certidão de condomínio: evite prejuízo na compra", "z-ygvnvU9uQ", 1, ""),
        ("Contratar corretor de imóveis ainda vale a pena?", "uOag5Xn7GGw", 4, "Para o imposto sobre o ganho na venda, confirme a alíquota com um contador."),
    ],
}

# Fora do rodapé por contrariarem a trilha (conferidos em 31/12/2026):
#   7qJT1XQfNJI prevê o sorteio · AWNeNjXLfBg "no máximo três meses" · XvWmte8rWmE CPF compra imóvel do próprio CNPJ
#   cJPUo5GgN-I 1,2% ao ano contra financiamento · tQUhPzNsAZk e UMm6FoYbprc consórcio sempre mais vantajoso
#   B9RDDTV1g5w milionário · mHYlQUoiJ2Q método infalível · TUzdrKOZUb0 Airbnb 30 dias ocupado
#   dZ8We9Pz7DM, ACBK3a7lemw e 6pDYMy2r32w ganho na revenda e inquilino paga tudo · sfMQMz-SW_4 financiamento "só juros" por 15 anos
#   5iOJL44e0-k economia de até 57% · 2YKFMn25c8E soma 12% ao ano por 30 anos como 360% · 9Hos1yzxPBc cita o Banco do Brasil
# Sem transcrição para conferir: hzMSiKoZnWk, 77c8yjJtivs, 0SivDgsjcjg
