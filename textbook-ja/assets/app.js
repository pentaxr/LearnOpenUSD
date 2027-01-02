const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
/* 前回の続き（目次で使う） */
LP.setLast(CH.id);
/* 章内ナビ：使わない項目を隠し、今いる項目を強調 */
(()=>{const links=$$('nav.toc a');links.forEach(a=>{if(!document.getElementById(a.hash.slice(1)))a.remove()});
  const L=$$('nav.toc a'),secs=L.map(a=>document.getElementById(a.hash.slice(1)));let cur=null;
  const upd=()=>{const y=120;let k=0;secs.forEach((s,i)=>{if(s.getBoundingClientRect().top<=y+4)k=i});
    if(k!==cur){cur=k;L.forEach((a,i)=>a.setAttribute('aria-current',i===k?'true':'false'));const a=L[k],n=a.parentNode;n.scrollTo({left:a.offsetLeft-n.clientWidth/2+a.clientWidth/2,behavior:'smooth'})}};
  addEventListener('scroll',upd,{passive:true});upd();})();
/* タブ */
$$('.tabs').forEach(t=>t.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const g=t.dataset.group;
  $$('button',t).forEach(x=>x.setAttribute('aria-selected',x===b));
  $$('.tabpanel[data-group="'+g+'"]').forEach(p=>p.classList.toggle('on',p.dataset.t===b.dataset.t));}));
/* Copy */
document.addEventListener('click',e=>{const b=e.target.closest('.cp');if(!b)return;const t=b.closest('.code').querySelector('pre').innerText;
  try{navigator.clipboard.writeText(t).then(()=>{b.textContent='Copied';setTimeout(()=>b.textContent='Copy',1200)},()=>{b.textContent='×'})}catch(_){b.textContent='×'}});
/* 用語カード */
$('#cards .cards').innerHTML=CH.cards.map(c=>`<div class="card" tabindex="0" role="button" aria-pressed="false"><div class="in"><div class="f" lang="en">${c[0]}<small lang="ja">タップで意味を見る</small></div><div class="b"><strong>${c[1]}</strong>${c[2]}</div></div></div>`).join('');
const flip=c=>{c.classList.toggle('flip');c.setAttribute('aria-pressed',c.classList.contains('flip'))};
$('#cards .cards').addEventListener('click',e=>{const c=e.target.closest('.card');c&&flip(c)});
$('#cards .cards').addEventListener('keydown',e=>{const c=e.target.closest('.card');if(c&&(e.key==='Enter'||e.key===' ')){e.preventDefault();flip(c)}});
/* クイズ */
let score=0,answered=0;
$('.quiz').innerHTML=CH.quiz.map((q,i)=>{const c=q.o[q.a];return `<div class="q" data-i="${i}"><div class="qn">Q${i+1}｜${q.d}</div><div class="qen" lang="en">${q.en}</div>${q.o.map((o,j)=>`<button type="button" class="opt" data-j="${j}" lang="en">${'ABCD'[j]}. ${o[0]}</button>`).join('')}<div class="exp"><b>正解 ${'ABCD'[q.a]}</b>　${q.x}<div class="tr"><div><span class="tl">問い</span>${q.ja||q.en}</div><div><span class="tl">答え</span>${'ABCD'[q.a]}. ${c[1]||c[0]}</div></div></div></div>`}).join('');
const picks={};
const answer=(i,j)=>{const box=$$('.quiz .q')[i],q=CH.quiz[i];if(!box||!q||box.classList.contains('done')||!(j>=0&&j<q.o.length))return;
  box.classList.add('done');answered++;picks[i]=j;
  $$('.opt',box)[q.a].classList.add('ok');if(j!==q.a)$$('.opt',box)[j].classList.add('ng');else score++;
  $('.score').textContent=score+' / '+CH.quiz.length;
  if(answered===CH.quiz.length)LP.setScore(CH.id,score+'/'+CH.quiz.length);};
$('.quiz').addEventListener('click',e=>{const b=e.target.closest('.opt'),box=e.target.closest('.q');if(!b||!box)return;answer(+box.dataset.i,+b.dataset.j);KEEP.save()});
/* ---- 再利用ウィジェット ---- */
const W={};
const isColor=v=>/^(#[0-9a-f]{3,6}|red|blue|green|orange|yellow|gray|white|black|purple)$/i.test(v);
W.layers=(el,c)=>{const body=$('.wbody',el);const on=c.layers.map(l=>l.on!==false);
  body.innerHTML=`<div class="small muted">${esc(c.root||'stage.usda（ルート）')} の subLayers ↓ 上ほど強い</div>`+c.layers.map((l,i)=>`<label class="layer-row" data-i="${i}"><span class="str">${i===0?'強':i===c.layers.length-1?'弱':'↓'}</span><span class="nm">${esc(l.file)}</span><span class="sw"><input type="checkbox" ${on[i]?'checked':''} data-i="${i}"><span></span></span></label>`).join('')+'<div class="tree"></div>';
  const draw=()=>{const P={};if(c.base)for(const p in c.base)P[p]={type:c.base[p],src:c.rootFile||'root',v:{}};
    for(let i=c.layers.length-1;i>=0;i--){if(!on[i])continue;const l=c.layers[i];
      for(const p in (l.prims||{}))P[p]=Object.assign(P[p]||{v:{}},{type:l.prims[p],src:l.file});
      for(const p in (l.vals||{})){if(!P[p]){if(!c.overCreates)continue;P[p]={type:'(over)',src:l.file,v:{}}}for(const a in l.vals[p])P[p].v[a]=[l.vals[p][a],l.file]}}
    const order=c.order||[];const kids=p=>Object.keys(P).filter(k=>k.startsWith(p+'/')&&!k.slice(p.length+1).includes('/')).sort((a,b)=>{const x=order.indexOf(a),y=order.indexOf(b);return(x<0?999:x)-(y<0?999:y)});
    const node=p=>{const d=P[p],n=p.split('/').pop();const vals=Object.entries(d.v).map(([a,[v,f]])=>`<span class="val">${esc(a)}=${esc(v)}${isColor(v)?`<span class="swatch" style="background:${esc(v)}"></span>`:''} ←${esc(f)}</span>`).join('');
      const lab=`${esc(n)} <span class="val">${esc(d.type)}</span><span class="src-b">${esc(d.src)}</span>${vals}`;const k=kids(p);
      return k.length?`<details open><summary>${lab}</summary>${k.map(node).join('')}</details>`:`<div class="leaf">${lab}</div>`};
    const roots=Object.keys(P).filter(k=>k.split('/').length===2).sort((a,b)=>{const x=order.indexOf(a),y=order.indexOf(b);return(x<0?999:x)-(y<0?999:y)});
    $('.tree',body).innerHTML='<div class="small muted">合成結果（Stage）</div>'+(roots.length?roots.map(node).join(''):'<div class="muted">（プリムなし）</div>');};
  body.addEventListener('change',e=>{const i=+e.target.dataset.i;on[i]=e.target.checked;$(`.layer-row[data-i="${i}"]`,body).classList.toggle('off',!on[i]);draw()});
  c.layers.forEach((l,i)=>{if(!on[i])$(`.layer-row[data-i="${i}"]`,body).classList.add('off')});draw();};
W.sorter=(el,c)=>{const body=$('.wbody',el);let cur=c.items.map((x,i)=>i);
  do{cur.sort(()=>Math.random()-.5)}while(cur.every((x,i)=>x===i)&&cur.length>1);
  const draw=(chk)=>{body.innerHTML=`<div class="small muted">${esc(c.top||'上')}</div>`+cur.map((k,i)=>`<div class="sort-row ${chk?(k===i?'ok':'ng'):''}"><span class="lab">${c.items[k][0]}${chk&&c.items[k][1]?`<br><span class="small muted">${c.items[k][1]}</span>`:''}</span><button type="button" data-u="${i}" aria-label="上へ">▲</button><button type="button" data-d="${i}" aria-label="下へ">▼</button></div>`).join('')+`<div class="small muted">${esc(c.bottom||'下')}</div><p><button type="button" class="wbtn" data-chk="1">答え合わせ</button> <span class="res small"></span></p>`;
    if(chk){const n=cur.filter((k,i)=>k===i).length;$('.res',body).textContent=n===cur.length?'全問正解！ '+(c.ok||''):`${n} / ${cur.length} 正しい位置。赤い行を動かしてもう一度。`}};
  body.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
    if(b.dataset.chk)return draw(true);const i=+(b.dataset.u??b.dataset.d),j=b.dataset.u!==undefined?i-1:i+1;if(j<0||j>=cur.length)return;[cur[i],cur[j]]=[cur[j],cur[i]];draw(false)});draw(false);};
W.choice=(el,c)=>{const body=$('.wbody',el);
  body.innerHTML=(c.prompt?`<div class="small">${c.prompt}</div>`:'')+`<div class="chips">${c.options.map((o,i)=>`<button type="button" aria-pressed="${i===(c.start||0)}" data-i="${i}">${o.label}</button>`).join('')}</div><div class="cpanel"></div>`;
  const show=i=>{$$('.chips button',body).forEach((b,k)=>b.setAttribute('aria-pressed',k===i));$('.cpanel',body).innerHTML=c.options[i].html};
  body.addEventListener('click',e=>{const b=e.target.closest('.chips button');b&&show(+b.dataset.i)});show(c.start||0);};
W.tree=(el,c)=>{const body=$('.wbody',el);
  const node=n=>{const lab=`${esc(n.n)}${n.t?` <span class="val">${esc(n.t)}</span>`:''}${n.b?`<span class="src-b">${esc(n.b)}</span>`:''}`;const info=n.i?` data-info="${esc(n.i)}"`:'';
    return n.c&&n.c.length?`<details ${n.closed?'':'open'}><summary${info}>${lab}</summary>${n.c.map(node).join('')}</details>`:`<div class="leaf"${info}>${lab}</div>`};
  body.innerHTML=`<div class="tree">${c.tree.map(node).join('')}</div><div class="log">${c.hint||'項目をタップすると説明が出ます。'}</div>`;
  body.addEventListener('click',e=>{const t=e.target.closest('[data-info]');if(t)$('.log',body).innerHTML=t.dataset.info});};

/* ---- 更新で再読み込みされても、読んでいた位置と解いた問題を戻す ---- */
const KEEP=(()=>{const K='lousd-keep-'+CH.id,hot=window.claude&&window.claude.hot;
  const state=()=>({id:CH.id,y:Math.round(scrollY),picks,open:$$('details').map((d,i)=>d.open?i:-1).filter(i=>i>=0),t:Date.now()});
  const save=()=>{try{sessionStorage.setItem(K,JSON.stringify(state()))}catch(e){}};
  const apply=d=>{if(!d||d.id!==CH.id)return;
    Object.keys(d.picks||{}).forEach(i=>answer(+i,+d.picks[i]));
    const ds=$$('details');(d.open||[]).forEach(i=>{if(ds[i])ds[i].open=true});
    if(d.y>0){const go=()=>scrollTo({top:d.y,behavior:'instant'});requestAnimationFrame(go);setTimeout(go,300);setTimeout(go,900)}};
  let tm;addEventListener('scroll',()=>{clearTimeout(tm);tm=setTimeout(save,250)},{passive:true});
  addEventListener('toggle',save,true);addEventListener('pagehide',save);
  if(hot&&hot.snapshot)try{hot.snapshot(state)}catch(e){}
  let d=null;try{d=JSON.parse(sessionStorage.getItem(K)||'null')}catch(e){}
  if(d&&Date.now()-d.t>6*3600e3)d=null;
  const boot=x=>apply(x&&x.id===CH.id?x:d);
  if(hot&&hot.ready)try{hot.ready(boot)}catch(e){boot(null)}else boot(null);
  return {save};})();
