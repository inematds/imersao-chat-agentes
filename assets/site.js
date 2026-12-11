/* Imersão Do chat ao agente — tema, abas de sistema, copiar comando e modo apresentação. */
(function(){
  var T = window.TXT || {};
  var b = document.body, K = 'imersao-chat-agentes-theme', t = document.getElementById('tema');
  function rot(){ if(t) t.textContent = b.classList.contains('light') ? T.temaEscuro : T.temaClaro; }
  try{ if(localStorage.getItem(K) === 'light') b.classList.add('light'); }catch(e){}
  rot();
  if(t) t.addEventListener('click', function(){
    var l = b.classList.toggle('light'); rot();
    try{ localStorage.setItem(K, l ? 'light' : 'dark'); }catch(e){}
  });

  /* abas Mac/Linux × Windows: a escolha vale para a página inteira e fica salva */
  var KS = 'imersao-chat-agentes-so';
  function escolhe(so){
    document.querySelectorAll('.term').forEach(function(term){
      var abas = term.querySelectorAll('.aba');
      if(!abas.length) return;
      var achou = false;
      abas.forEach(function(a){ if(a.dataset.so === so) achou = true; });
      if(!achou) return;
      abas.forEach(function(a){
        var on = a.dataset.so === so;
        a.setAttribute('aria-selected', on ? 'true' : 'false');
        var pre = term.querySelector('pre[data-so="' + a.dataset.so + '"]');
        if(pre) pre.hidden = !on;
      });
    });
  }
  document.querySelectorAll('.aba').forEach(function(a){
    a.addEventListener('click', function(){
      escolhe(a.dataset.so);
      /* só a escolha de sistema do PC fica salva; abas como GitHub, VPS ou cmd não apagam a escolha */
      var so = a.dataset.so === 'mac' ? 'maclinux' : a.dataset.so;
      if(so === 'maclinux' || so === 'windowspower'){ try{ localStorage.setItem(KS, so); }catch(e){} }
    });
  });
  try{ var s = localStorage.getItem(KS); if(s){ escolhe(s); if(s === 'maclinux') escolhe('mac'); } }catch(e){}

  /* copiar: só as linhas de comando (sem prompt, sem comentário, sem saída) */
  function copiaTexto(txt, ok, falha){
    var a = document.createElement('textarea'); a.value = txt; a.setAttribute('readonly', '');
    a.style.position = 'fixed'; a.style.opacity = '0'; document.body.appendChild(a); a.select();
    var feito = false; try{ feito = document.execCommand('copy'); }catch(e){}
    document.body.removeChild(a);
    if(feito){ ok(); return; }
    if(navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(txt).then(ok, falha);
    } else falha();
  }
  document.querySelectorAll('.copia').forEach(function(btn){
    btn.addEventListener('click', function(){
      var term = btn.closest('.term');
      var pre = [].slice.call(term.querySelectorAll('pre')).filter(function(p){ return !p.hidden; })[0];
      if(!pre) return;
      var cmds = [].slice.call(pre.querySelectorAll('.cmd'));
      var linhas = cmds.map(function(c){ return c.textContent; });
      var orig = btn.dataset.orig || (btn.dataset.orig = btn.textContent);
      var txt = linhas.join('\n'), rotulo = T.copiado;
      if(term.dataset.linha){
        var n = +(pre.dataset.i || 0);
        cmds.forEach(function(c){ c.classList.remove('ativa'); });
        cmds[n].classList.add('ativa');
        txt = linhas[n]; rotulo = T.copiado + ' ' + (n + 1) + '/' + linhas.length;
        pre.dataset.i = (n + 1) % linhas.length;
      }
      copiaTexto(txt, function(){
        btn.textContent = rotulo; setTimeout(function(){ btn.textContent = orig; }, 1800);
      }, function(){
        btn.textContent = T.selecione;
        var r = document.createRange(); r.selectNodeContents(pre);
        var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r);
      });
    });
  });

  /* modo apresentação: um slide por tela; ← → navegam, Esc sai */
  var slides = [].slice.call(document.querySelectorAll('.slide'));
  var botoes = document.querySelectorAll('[data-apresentar]');
  if(!slides.length){ botoes.forEach(function(x){ x.hidden = true; }); return; }
  var i = 0, ctl = document.querySelector('.controle'), cont = ctl && ctl.querySelector('span');
  function mostra(n){
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach(function(s, k){ s.classList.toggle('atual', k === i); });
    if(cont) cont.textContent = (i + 1) + ' / ' + slides.length;
    window.scrollTo(0, 0);
  }
  function entra(){ b.classList.add('apresenta'); mostra(i); }
  function sai(){
    b.classList.remove('apresenta');
    slides.forEach(function(s){ s.classList.remove('atual'); });
    slides[i].scrollIntoView();
  }
  botoes.forEach(function(x){ x.addEventListener('click', entra); });
  if(ctl){
    ctl.querySelector('[data-ant]').addEventListener('click', function(){ mostra(i - 1); });
    ctl.querySelector('[data-prox]').addEventListener('click', function(){ mostra(i + 1); });
    ctl.querySelector('[data-sair]').addEventListener('click', sai);
  }
  document.addEventListener('keydown', function(e){
    if(!b.classList.contains('apresenta')) return;
    if(e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' '){ e.preventDefault(); mostra(i + 1); }
    else if(e.key === 'ArrowLeft' || e.key === 'PageUp'){ e.preventDefault(); mostra(i - 1); }
    else if(e.key === 'Escape'){ sai(); }
  });
  var m = location.hash.match(/^#apresentar(?:-(\d+))?$/);
  if(m){ i = m[1] ? parseInt(m[1], 10) - 1 : 0; entra(); }
})();
