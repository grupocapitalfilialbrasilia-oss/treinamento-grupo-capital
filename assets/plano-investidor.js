// Réplica da planilha Plano Investidor (aula extra-plano-investidor): campos amarelos, contas e exercício.
(function () {
  var caixa = document.getElementById('planilha-pi');
  if (!caixa) return;

  var PADRAO = { B2: 1000000, B10: 148, B11: 4729.98, B14: 0.0429, F12: 0.0978, F13: 0.0048, F14: 0.0725, F15: 0.0718 };
  var EXERCICIO = Object.assign({}, PADRAO, { B2: 600000, B11: 2837.99 });
  var PORCENTO = { B14: 1, F12: 1, F13: 1, F14: 1, F15: 1 };
  var S = Object.assign({}, PADRAO);

  // Mesmo ARRED da planilha: duas casas, meio centavo para longe do zero.
  function r2(x) { return Math.sign(x) * Math.round((Math.abs(x) + 1e-9) * 100) / 100; }

  function calcular(s) {
    var n = s.B10, carta = s.B2, entrada = r2(carta * 0.5), juros = Math.pow(1 + s.F12, 1 / 12) - 1;
    // Parcelas: a cada 12 meses o saldo restante é reajustado e dividido pelas parcelas que faltam.
    var saldo = r2(n * s.B11), totalParcelas = 0, parcelas = [];
    for (var falta = n, primeira = true; falta > 0; falta -= 12, primeira = false) {
      var parcela = primeira ? s.B11 : r2(saldo / falta), meses = Math.min(12, falta);
      var pago = falta <= 12 ? saldo : r2(parcela * 12);
      for (var k = 0; k < meses; k++) parcelas.push(parcela);
      if (falta <= 12) parcelas[parcelas.length - 1] = r2(pago - parcela * (meses - 1));
      totalParcelas += pago;
      saldo = r2(saldo - pago);
      if (falta > 12) saldo = r2(saldo + r2(saldo * s.B14));
    }
    var aluguel = r2(carta * s.F13), totalAluguel = 0, sobras = 0, negativos = 0, primeiro = 0, ultimoAluguel = 0;
    for (var m = 0; m < n; m++) {
      ultimoAluguel = r2(aluguel * Math.pow(1 + s.F14, Math.floor(m / 12)));
      var dif = r2(ultimoAluguel - parcelas[m]);
      if (m === 0) primeiro = dif;
      if (dif < 0) negativos++;
      totalAluguel += ultimoAluguel;
      sobras = r2(sobras * (1 + juros) + Math.max(0, dif)); // só a sobra positiva entra, como na planilha
    }
    totalAluguel = r2(totalAluguel); totalParcelas = r2(totalParcelas);
    var imovel = r2(carta * Math.pow(1 + s.F15, n / 12)), guardado = carta - entrada;
    var simples = r2(guardado * juros * n), composto = guardado * Math.pow(1 + juros, n), selic = r2(carta * Math.pow(1 + juros, n));
    return {
      B7: carta, B8: entrada, B9: carta - entrada, B12: r2(n * s.B11), B13: aluguel, B23: imovel, B46: totalParcelas,
      D61: primeiro, negativos: negativos,
      B303: imovel + totalAluguel, C303: guardado + imovel + sobras + simples, D303: composto + imovel + sobras,
      E303: 2 * imovel + 2 * sobras, F303: selic,
      B304: ultimoAluguel + totalAluguel * juros, C304: ultimoAluguel + (guardado + simples + sobras) * juros,
      D304: ultimoAluguel + (composto + sobras) * juros, E304: 2 * (ultimoAluguel + sobras * juros), F304: selic * juros
    };
  }

  function numero(x) { return x.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function reais(x) { return (x < 0 ? '−' : '') + 'R$ ' + numero(Math.abs(x)); }
  function ler(txt) {
    var t = String(txt).replace(/[−–]/g, '-').replace(/[^\d.,-]/g, '');
    if (t.indexOf(',') >= 0) t = t.replace(/\./g, '').replace(',', '.');
    else if (/^-?\d{1,3}(\.\d{3})+$/.test(t)) t = t.replace(/\./g, '');
    return t === '' ? NaN : Number(t);
  }
  function mostrar(id) { return id === 'B10' ? String(S[id]) : PORCENTO[id] ? numero(S[id] * 100) + '%' : numero(S[id]); }
  function valido(id, v) {
    if (!isFinite(v)) return false;
    if (id === 'B10') return v >= 1 && v <= 180 && v === Math.round(v);
    if (id === 'F15') return v > -0.5 && v <= 1;
    return PORCENTO[id] ? v >= 0 && v <= 1 : v > 0 && v <= 1e9;
  }

  var campos = caixa.querySelectorAll('input[data-campo]');
  var aviso = document.getElementById('pi-aviso');

  function desenhar(formatar) {
    var c = calcular(S), saidas = caixa.querySelectorAll('[data-saida]');
    for (var i = 0; i < saidas.length; i++) saidas[i].textContent = reais(c[saidas[i].getAttribute('data-saida')]);
    if (formatar) for (var j = 0; j < campos.length; j++) {
      campos[j].value = mostrar(campos[j].getAttribute('data-campo'));
      campos[j].removeAttribute('aria-invalid');
    }
    var msgs = [];
    if (S.B2 !== PADRAO.B2 && S.B11 === PADRAO.B11) msgs.push('Você mudou o capital, mas a parcela em B11 continua a do exemplo. Troque pela parcela da nova proposta.');
    if (c.D61 < 0) msgs.push('Faltam ' + reais(-c.D61) + ' no primeiro mês.');
    if (c.negativos) msgs.push('A parcela passa do aluguel em ' + c.negativos + (c.negativos === 1 ? ' mês' : ' meses') + ', e os cenários não descontam esse valor. O resultado real seria menor.');
    aviso.textContent = msgs.length ? msgs.join(' ') : 'O aluguel cobre a parcela em todos os meses, sem contar vacância e despesas.';
    aviso.className = msgs.length ? 'atencao' : 'regra';
  }

  function digitou(ev, terminou) {
    var id = ev.target.getAttribute('data-campo');
    if (!id) return;
    var v = ler(ev.target.value);
    if (PORCENTO[id]) v = Number((v / 100).toFixed(8));
    if (valido(id, v)) {
      S[id] = v;
      ev.target.removeAttribute('aria-invalid');
      desenhar(false);
      if (terminou) ev.target.value = mostrar(id);
    } else if (terminou) {
      ev.target.setAttribute('aria-invalid', 'true');
      aviso.className = 'atencao';
      aviso.textContent = 'Valor não aceito em ' + id + (id === 'B10' ? '. Use de 1 a 180 parcelas. Acima disso, a planilha original também erra a conta: fale com o estrategista.' : '. Confira o número digitado.') + ' Os resultados ainda usam o valor anterior.';
    }
  }
  caixa.addEventListener('input', function (ev) { digitou(ev, false); });
  caixa.addEventListener('change', function (ev) { digitou(ev, true); });

  function usar(valores) { S = Object.assign({}, S, valores); desenhar(true); }
  document.getElementById('pi-restaurar').addEventListener('click', function () { usar(PADRAO); });
  document.getElementById('pi-teste').addEventListener('click', function () { usar({ F14: 0.0429, F15: 0.0429 }); });

  // Exercício do cliente com R$ 600 mil
  var resposta = document.getElementById('pi-resposta');
  document.getElementById('pi-preencher').addEventListener('click', function () {
    usar(EXERCICIO);
    resposta.textContent = 'Preenchido. Volte à planilha e leia as células D61 e E303.';
    caixa.scrollIntoView({ block: 'start', behavior: 'smooth' });
  });
  document.getElementById('pi-conferir').addEventListener('click', function () {
    var sobra = ler(document.getElementById('pi-r1').value), dois = ler(document.getElementById('pi-r2').value);
    if (!isFinite(sobra) || !isFinite(dois)) { resposta.textContent = 'Preencha as duas respostas para conferir.'; return; }
    if (Math.abs(dois) < 1000) dois *= 1e6; // aceita "3,16" como milhões
    var certo = calcular(EXERCICIO), esqueceu = calcular(Object.assign({}, EXERCICIO, { B11: PADRAO.B11 }));
    var ok1 = Math.abs(sobra - certo.D61) < 1, ok2 = Math.abs(dois - certo.E303) < 6000;
    if (ok1 && ok2) resposta.textContent = 'Certo! Sobram ' + reais(certo.D61) + ' no primeiro mês, e o cenário 2C projeta ' + reais(certo.E303) + '.';
    else if (Math.abs(sobra - esqueceu.D61) < 1 || Math.abs(dois - esqueceu.E303) < 6000) resposta.textContent = 'Quase. Você trocou o capital, mas esqueceu a parcela. Digite 2.837,99 em B11.';
    else resposta.textContent = (ok1 ? 'A sobra está certa. Confira o cenário 2C em E303.' : ok2 ? 'O cenário 2C está certo. Confira a sobra em D61.' : 'Ainda não.') + ' Veja se B2 está com 600.000, B11 com 2.837,99 e se as outras células estão com os valores originais.';
  });

  desenhar(true);
  window.planoInvestidor = { calcular: calcular, PADRAO: PADRAO, EXERCICIO: EXERCICIO };
})();
