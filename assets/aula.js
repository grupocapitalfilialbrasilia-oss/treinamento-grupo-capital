// Leitura em voz alta (voz do navegador, português) e marcação de aula concluída.
(function () {
  var CHAVE = 'gc-treinamentos-feitos';
  function lerFeitos() { try { return JSON.parse(localStorage.getItem(CHAVE)) || {}; } catch (e) { return {}; } }
  function salvarFeitos(f) { try { localStorage.setItem(CHAVE, JSON.stringify(f)); } catch (e) {} }

  // Concluída
  var cb = document.getElementById('concluida');
  var id = document.body.getAttribute('data-aula');
  if (cb && id) {
    cb.checked = !!lerFeitos()[id];
    cb.addEventListener('change', function () {
      var f = lerFeitos();
      if (cb.checked) f[id] = new Date().toISOString(); else delete f[id];
      salvarFeitos(f);
    });
  }

  // Ouvir
  var synth = window.speechSynthesis;
  var btn = document.getElementById('ouvir');
  var btnParar = document.getElementById('parar');
  var selVel = document.getElementById('velocidade');
  var estado = document.getElementById('estado');
  if (!btn) return;
  if (!synth || typeof SpeechSynthesisUtterance === 'undefined') {
    btn.disabled = true;
    estado.textContent = 'Este navegador não lê em voz alta. Use o Chrome ou o Edge.';
    return;
  }

  var voz = null;
  function escolherVoz() {
    var vozes = synth.getVoices().filter(function (v) { return /^pt(-|_)?BR/i.test(v.lang) || /portugu.s.*brasil/i.test(v.name); });
    if (!vozes.length) vozes = synth.getVoices().filter(function (v) { return /^pt/i.test(v.lang); });
    var pref = [/natural|online/i, /francisca|thalita|antonio/i, /google/i, /maria|daniel/i];
    for (var i = 0; i < pref.length && !voz; i++) {
      for (var j = 0; j < vozes.length; j++) { if (pref[i].test(vozes[j].name)) { voz = vozes[j]; break; } }
    }
    if (!voz && vozes.length) voz = vozes[0];
  }
  escolherVoz();
  if (synth.onvoiceschanged !== undefined) synth.onvoiceschanged = function () { voz = null; escolherVoz(); };

  var trechos = [];
  var atual = 0;
  var tocando = false;
  var pausado = false;

  function montarTrechos() {
    var alvo = document.getElementById('conteudo');
    var els = alvo.querySelectorAll('h1, h2, h3, p, li, td, .fala, .calc .titulo, summary');
    trechos = [];
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (el.closest('.player') || el.closest('[data-nao-ler]')) continue;
      if (el.tagName === 'P' && el.closest('li, td')) continue;
      var txt = (el.innerText || '').replace(/\s+/g, ' ').trim();
      if (!txt) continue;
      // leitura mais natural de símbolos usados nas contas
      txt = txt.replace(/×/g, ' vezes ').replace(/÷/g, ' dividido por ').replace(/−/g, ' menos ')
               .replace(/→/g, ', ').replace(/a\.m\./g, 'ao mês').replace(/a\.a\./g, 'ao ano')
               .replace(/\bR\$\s?/g, 'R$ ').replace(/\bD\+(\d+)/g, 'D mais $1');
      trechos.push({ el: el, txt: txt });
    }
  }

  function limparDestaque() {
    var l = document.querySelectorAll('.lendo');
    for (var i = 0; i < l.length; i++) l[i].classList.remove('lendo');
  }

  function falar() {
    if (atual >= trechos.length) { parar(); estado.textContent = 'Fim da aula. Marque “Concluí esta aula” lá embaixo.'; return; }
    var t = trechos[atual];
    limparDestaque();
    t.el.classList.add('lendo');
    var r = t.el.getBoundingClientRect();
    if (r.top < 90 || r.bottom > window.innerHeight - 40) t.el.scrollIntoView({ block: 'center', behavior: 'smooth' });
    var u = new SpeechSynthesisUtterance(t.txt);
    u.lang = 'pt-BR';
    if (voz) u.voice = voz;
    u.rate = parseFloat(selVel.value) || 1;
    u.onend = function () { if (tocando && !pausado) { atual++; falar(); } };
    u.onerror = function (e) { if (e.error !== 'interrupted' && e.error !== 'canceled' && tocando) { atual++; falar(); } };
    estado.textContent = 'Lendo ' + (atual + 1) + ' de ' + trechos.length + (voz ? ' · voz: ' + voz.name.replace(/Microsoft |Online \(Natural\) - /g, '') : '');
    synth.speak(u);
  }

  function iniciar() {
    montarTrechos();
    // começa do trecho visível no topo da tela, se o leitor já rolou a página
    atual = 0;
    for (var i = 0; i < trechos.length; i++) { if (trechos[i].el.getBoundingClientRect().bottom > 100) { atual = i; break; } }
    tocando = true; pausado = false;
    btn.textContent = '⏸ Pausar';
    synth.cancel();
    falar();
  }
  function pausar() { pausado = true; synth.cancel(); btn.textContent = '▶ Continuar'; estado.textContent = 'Pausado no trecho ' + (atual + 1) + ' de ' + trechos.length + '.'; }
  function continuar() { pausado = false; btn.textContent = '⏸ Pausar'; falar(); }
  function parar() { tocando = false; pausado = false; synth.cancel(); limparDestaque(); btn.textContent = '🔊 Ouvir esta aula'; estado.textContent = 'Clique para ouvir a aula enquanto lê.'; }

  btn.addEventListener('click', function () {
    if (!tocando) iniciar(); else if (pausado) continuar(); else pausar();
  });
  btnParar.addEventListener('click', parar);
  selVel.addEventListener('change', function () { if (tocando && !pausado) { synth.cancel(); falar(); } });
  // clicar num parágrafo durante a leitura pula para ele
  document.getElementById('conteudo').addEventListener('dblclick', function (e) {
    if (!tocando) return;
    for (var i = 0; i < trechos.length; i++) {
      if (trechos[i].el === e.target || trechos[i].el.contains(e.target)) { atual = i; pausado = false; btn.textContent = '⏸ Pausar'; synth.cancel(); falar(); break; }
    }
  });
  window.addEventListener('beforeunload', function () { synth.cancel(); });
  // Chrome para leituras longas em segundo plano; isso mantém a fala ativa
  setInterval(function () { if (tocando && !pausado && synth.speaking) { synth.pause(); synth.resume(); } }, 10000);
})();
