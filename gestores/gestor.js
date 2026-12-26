// Capacitação dos gestores: aula do dia, lembrete na agenda e anotações. Tudo salvo só no navegador.
(function () {
  function ler(k) { try { return JSON.parse(localStorage.getItem(k)) || {}; } catch (e) { return {}; } }
  function salvar(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  window.Gestor = { ler: ler, salvar: salvar };
  var $ = function (id) { return document.getElementById(id); };

  // Anotação do dia
  var nota = $('nota'), id = document.body.getAttribute('data-aula');
  if (nota && id) {
    nota.value = ler('gc-gestor-notas')[id] || '';
    nota.addEventListener('input', function () {
      var n = ler('gc-gestor-notas');
      if (nota.value.trim()) n[id] = nota.value; else delete n[id];
      salvar('gc-gestor-notas', n);
    });
  }
  if (typeof DIAS === 'undefined') return;

  // Aula de hoje
  var dia = function (d) { return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); };
  function montar() {
    var feitos = ler('gc-treinamentos-feitos'), total = DIAS.length;
    var prontos = DIAS.filter(function (a) { return feitos[a.id]; });
    var prox = DIAS.find(function (a) { return !feitos[a.id]; });
    var hoje = dia(new Date());
    var feitaHoje = prontos.some(function (a) { return dia(new Date(feitos[a.id])) === hoje; });
    document.querySelectorAll('.aula[data-id]').forEach(function (el, i) {
      var ok = !!feitos[el.dataset.id];
      el.classList.toggle('feita', ok);
      el.querySelector('.n').textContent = ok ? '✓' : i + 1;
    });
    var h = '';
    for (var s = 0; s < total; s += 5) h += '<div>' + DIAS.slice(s, s + 5).map(function (a) {
      return '<i class="' + (feitos[a.id] ? 'ok' : a === prox ? 'agora' : '') + '"></i>'; }).join('') + '</div>';
    $('dias').innerHTML = h;
    if (prox) {
      var n = DIAS.indexOf(prox) + 1;
      $('hoje-rot').textContent = feitaHoje ? 'A de hoje está feita. Próxima aula' : 'Aula de hoje';
      $('hoje-titulo').textContent = prox.titulo;
      $('hoje-resumo').textContent = prox.resumo;
      $('hoje-link').href = prox.href;
      $('hoje-link').textContent = (feitaHoje ? 'Adiantar o dia ' : 'Começar o dia ') + n + ' →';
    } else {
      $('hoje-rot').textContent = 'Capacitação concluída';
      $('hoje-titulo').textContent = 'Agora é o seu plano de 90 dias';
      $('hoje-resumo').textContent = 'Use os 10 minutos para olhar o painel, observar e treinar a equipe.';
      $('hoje-link').href = 'ferramentas.html#plano';
      $('hoje-link').textContent = 'Abrir o plano →';
    }
    $('frase').textContent = !prontos.length ? 'Nenhum dos ' + total + ' dias concluído ainda.'
      : prontos.length === 1 ? '1 de ' + total + ' dias concluído.' : prontos.length + ' de ' + total + ' dias concluídos.';
  }
  montar();
  window.addEventListener('pageshow', montar);

  // Lembrete: 10 minutos, de segunda a sexta, 25 vezes, a partir do próximo dia útil
  var REGRA = 'RRULE:FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR;COUNT=' + DIAS.length;
  var TITULO = 'Gestor do ecossistema: 10 minutos', p2 = function (n) { return ('0' + n).slice(-2); };
  function horario() {
    var hm = ($('hora').value || '08:15').split(':'), d = new Date();
    d.setDate(d.getDate() + 1);
    while (d.getDay() === 0 || d.getDay() === 6) d.setDate(d.getDate() + 1);
    d.setHours(+hm[0], +hm[1], 0, 0);
    var f = new Date(d.getTime() + 600000);
    var t = function (x) { return x.getFullYear() + p2(x.getMonth() + 1) + p2(x.getDate()) + 'T' + p2(x.getHours()) + p2(x.getMinutes()) + '00'; };
    return [t(d), t(f)];
  }
  var link = location.href.split('#')[0];
  function google() {
    var h = horario();
    $('google').href = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(TITULO) +
      '&dates=' + h[0] + '/' + h[1] + '&ctz=America/Sao_Paulo&recur=' + encodeURIComponent(REGRA) + '&details=' + encodeURIComponent('Aula do dia: ' + link);
  }
  google();
  $('hora').addEventListener('input', google);
  $('ics').addEventListener('click', function () {
    var h = horario();
    var txt = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Grupo Capital DF//Gestor//PT', 'BEGIN:VEVENT', 'UID:gestor-' + h[0] + '@grupocapitaldf',
      'DTSTAMP:' + new Date().toISOString().replace(/[-:]|\.\d+/g, ''), 'DTSTART:' + h[0], 'DTEND:' + h[1], REGRA,
      'SUMMARY:' + TITULO, 'DESCRIPTION:Aula do dia: ' + link, 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + TITULO, 'TRIGGER:PT0M', 'END:VALARM',
      'END:VEVENT', 'END:VCALENDAR', ''].join('\r\n');
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([txt], { type: 'text/calendar' }));
    a.download = 'gestor-10-minutos.ics';
    document.body.appendChild(a); a.click(); a.remove();
  });
})();
