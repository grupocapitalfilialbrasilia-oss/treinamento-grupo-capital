// Áudio da aula com a Sarah (gravado), destaque do trecho lido e marcação de aula concluída.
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

  // Ouvir com a Sarah
  var audio = document.getElementById('sarah');
  var btn = document.getElementById('ouvir');
  var btnParar = document.getElementById('parar');
  var selVel = document.getElementById('velocidade');
  var estado = document.getElementById('estado');
  if (!audio || !btn) return;

  var trechos = [];   // [[seg, inicio em segundos], ...]
  var atual = -1;
  var MSG = 'A Sarah lê a aula com você e marca o trecho na tela. Dois cliques num trecho pulam o áudio para ele. Voz gerada por computador.';

  fetch(audio.getAttribute('src').replace(/\.mp3$/, '.json'))
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (d) { if (d && d.trechos) trechos = d.trechos; })
    .catch(function () {});

  function el(seg) { return document.querySelector('#conteudo [data-seg="' + seg + '"]'); }
  function limparDestaque() {
    var l = document.querySelectorAll('.lendo');
    for (var i = 0; i < l.length; i++) l[i].classList.remove('lendo');
  }
  function destacar(i) {
    if (i === atual) return;
    atual = i;
    limparDestaque();
    if (i < 0) return;
    var e = el(trechos[i][0]);
    if (!e) return;
    e.classList.add('lendo');
    var r = e.getBoundingClientRect();
    if (r.top < 90 || r.bottom > window.innerHeight - 40) e.scrollIntoView({ block: 'center', behavior: 'smooth' });
  }
  function indicePorTempo(t) {
    var i = -1;
    for (var k = 0; k < trechos.length; k++) { if (trechos[k][1] <= t + 0.05) i = k; else break; }
    return i;
  }
  function mmss(s) { s = Math.max(0, Math.floor(s)); return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }

  audio.addEventListener('timeupdate', function () {
    destacar(indicePorTempo(audio.currentTime));
    if (!audio.paused) estado.textContent = 'Sarah lendo · ' + mmss(audio.currentTime) + (audio.duration ? ' de ' + mmss(audio.duration) : '');
  });
  audio.addEventListener('play', function () { btn.textContent = '⏸ Pausar'; });
  audio.addEventListener('pause', function () {
    if (audio.ended) return;
    btn.textContent = '▶ Continuar';
    estado.textContent = 'Pausado em ' + mmss(audio.currentTime) + '.';
  });
  audio.addEventListener('waiting', function () { estado.textContent = 'Carregando o áudio…'; });
  audio.addEventListener('ended', function () {
    btn.textContent = '▶ Ouvir de novo';
    limparDestaque(); atual = -1;
    estado.textContent = 'Fim da aula. Marque “Concluí esta aula” lá embaixo.';
  });
  audio.addEventListener('error', function () {
    btn.disabled = true;
    estado.textContent = 'O áudio desta aula ainda não está disponível.';
  });

  function tocar() {
    audio.playbackRate = parseFloat(selVel.value) || 1;
    var p = audio.play();
    if (p && p.catch) p.catch(function () { estado.textContent = 'Não foi possível tocar o áudio. Tente de novo.'; });
  }
  btn.addEventListener('click', function () {
    if (audio.paused) {
      // primeira vez: começa no trecho visível, se o leitor já rolou a página
      if (audio.currentTime === 0 && trechos.length && window.scrollY > 200) {
        for (var i = 0; i < trechos.length; i++) {
          var e = el(trechos[i][0]);
          if (e && e.getBoundingClientRect().bottom > 100) { audio.currentTime = trechos[i][1]; break; }
        }
      }
      tocar();
    } else audio.pause();
  });
  btnParar.addEventListener('click', function () {
    audio.pause(); audio.currentTime = 0;
    limparDestaque(); atual = -1;
    btn.textContent = '▶ Ouvir com a Sarah';
    estado.textContent = MSG;
  });
  selVel.addEventListener('change', function () { audio.playbackRate = parseFloat(selVel.value) || 1; });
  document.getElementById('conteudo').addEventListener('dblclick', function (ev) {
    var alvo = ev.target.closest('[data-seg]');
    if (!alvo) return;
    var seg = parseInt(alvo.getAttribute('data-seg'), 10);
    for (var i = 0; i < trechos.length; i++) {
      if (trechos[i][0] === seg) { audio.currentTime = trechos[i][1]; tocar(); break; }
    }
  });
})();
