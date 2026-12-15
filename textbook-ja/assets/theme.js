/* 共通：表示テーマ切り替え（自動→ライト→ダーク）、上部バーの影、読書進捗 */
(()=>{const root=document.documentElement,btn=document.getElementById('theme'),L={'':'自動','light':'ライト','dark':'ダーク'};
  const set=t=>{if(t)root.dataset.theme=t;else delete root.dataset.theme;try{t?localStorage.setItem('lousd-ja-theme',t):localStorage.removeItem('lousd-ja-theme')}catch(_){}
    if(btn){btn.setAttribute('aria-label','表示テーマ：'+L[t||'']+'（タップで切り替え）');btn.title='テーマ：'+L[t||''];}};
  set(root.dataset.theme||'');
  btn&&btn.addEventListener('click',()=>{const o=['','light','dark'];set(o[(o.indexOf(root.dataset.theme||'')+1)%3])});
  const bar=document.querySelector('.appbar'),pg=document.querySelector('#progress i');
  const on=()=>{const h=root,y=h.scrollTop||document.body.scrollTop;bar&&bar.classList.toggle('lift',y>8);
    if(pg)pg.style.width=(y/Math.max(1,h.scrollHeight-h.clientHeight)*100)+'%'};
  addEventListener('scroll',on,{passive:true});on();})();
