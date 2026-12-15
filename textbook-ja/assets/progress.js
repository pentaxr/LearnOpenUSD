/* 学習記録（クイズのベストスコア・前回の続き・模擬試験の途中経過）
   端末の localStorage は消えることがある（iPhone の Safari は使わない日が続くと消す、アプリやブラウザが変わると別物）。
   そこで claude.ai のアーティファクト用データベース（db、本人だけが読める data/users/<id>/）にも保存し、
   開くたびに両方を合わせる。サインインしていない閲覧では localStorage だけを使う。 */
window.LP=(()=>{const K='lousd-ja-',subs=[];
  const rd=(k,d)=>{try{const v=localStorage.getItem(K+k);return v==null?d:JSON.parse(v)}catch(_){return d}};
  const wr=(k,v)=>{try{localStorage.setItem(K+k,JSON.stringify(v))}catch(_){}};
  const num=s=>s?parseInt(s,10)||0:-1;
  const best=(a,b)=>!a?b:!b?a:(num(b)>num(a)?b:a);
  const mergeP=(a,b)=>{const s=Object.assign({},a.scores||{});const bs=b.scores||{};for(const k in bs)s[k]=best(s[k],bs[k]);
    const la=a.last||null,lb=b.last||null;return{scores:s,last:!la?lb:!lb?la:((lb.at||0)>(la.at||0)?lb:la)}};
  /* 旧形式（v1: lousd-ja-scores / lousd-ja-last）を取り込む */
  let oldLast=null;try{const r=localStorage.getItem(K+'last');if(r)oldLast={id:r,at:0}}catch(_){}
  let P=mergeP(rd('p2',{}),{scores:rd('scores',{}),last:oldLast});wr('p2',P);
  let E=rd('exam',null);
  let db=null,base='',synced=false;const chain={},timers={};
  const push=(name,body)=>{if(!db)return;const ref=db.doc(base+name);chain[name]=(chain[name]||Promise.resolve()).then(()=>ref.set(body)).catch(()=>{})};
  const later=(name,fn,ms)=>{clearTimeout(timers[name]);timers[name]=setTimeout(fn,ms)};
  const savP=()=>{wr('p2',P);later('p',()=>push('progress',JSON.parse(JSON.stringify(P))),800)};
  const emit=()=>subs.forEach(f=>{try{f()}catch(_){}});
  (async()=>{try{
    for(let i=0;i<25&&!(window.claude&&claude.use);i++)await new Promise(r=>setTimeout(r,200));
    if(!(window.claude&&claude.use))return;
    const [d,u]=await Promise.all([claude.use('db'),claude.use('user')]);if(!d||!u)return;
    const id=await u.id();if(!id)return;base='data/users/'+id+'/';
    const [ps,es]=await Promise.all([d.doc(base+'progress').get(),d.doc(base+'exam').get()]);
    db=d;const rp=ps.exists?ps.data():{};const m=mergeP(P,rp);
    const local=JSON.stringify(P),remote=JSON.stringify({scores:rp.scores||{},last:rp.last||null});
    P=m;wr('p2',P);
    if(JSON.stringify(m)!==remote&&!(ps.metadata&&ps.metadata.fromCache))push('progress',JSON.parse(JSON.stringify(P)));
    const re=es.exists?(es.data().st||null):null;
    if(re&&(!E||(re.at||0)>(E.at||0))){E=JSON.parse(JSON.stringify(re));wr('exam',E)}
    else if(E&&(!re||(E.at||0)>(re.at||0))&&!(es.metadata&&es.metadata.fromCache))push('exam',{st:E});
    synced=true;if(JSON.stringify(P)!==local||re)emit();
  }catch(_){}})();
  return{
    scores:()=>P.scores,
    setScore:(id,s)=>{const b=best(P.scores[id],s);if(b!==P.scores[id]){P.scores[id]=b;savP()}},
    last:()=>P.last&&P.last.id,
    setLast:id=>{P.last={id,at:Date.now()};savP()},
    exam:()=>E,
    setExam:st=>{st.at=Date.now();E=st;wr('exam',E);later('e',()=>push('exam',{st:JSON.parse(JSON.stringify(E))}),1500)},
    onSync:f=>subs.push(f),
    synced:()=>synced,
  }})();
