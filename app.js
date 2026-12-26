(()=>{
const D=document,H=D.documentElement,$=(s,r=D)=>r.querySelector(s),$$=(s,r=D)=>[...r.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const fmt=s=>{s=Math.max(0,Math.floor(s));return [s/3600,s/60%60,s%60].map(x=>String(Math.floor(x)).padStart(2,'0')).join(':')};

/* видео играет, только пока видно */
const seen=new Set();
const io=new IntersectionObserver(es=>es.forEach(({target:v,isIntersecting:on})=>{
  if(on){seen.add(v);if(!v.src)v.src=v.dataset.src;if(!calm)v.play().catch(()=>{})}
  else{seen.delete(v);v.pause()}
}),{rootMargin:'120px 0px',threshold:.15});
$$('.cam video').forEach(v=>{
  io.observe(v);
  const c=$('.osd-c',v.parentNode);
  if(v.dataset.at)v.addEventListener('timeupdate',()=>{c.textContent=fmt(+v.dataset.at+v.currentTime)});
  v.addEventListener('click',()=>v.paused?v.play():v.pause());
});

/* журнал и хендикам: та же сцена, другой взгляд */
const noise=$('#noise');
function hiss(ms){
  if(calm)return;
  const w=noise.width=160,h=noise.height=100,x=noise.getContext('2d'),im=x.createImageData(w,h),t0=performance.now();
  noise.style.display='block';
  (function f(t){
    const band=(t-t0)/ms*h*1.4-h*.2;
    for(let y=0;y<h;y++)for(let i=0;i<w;i++){const k=(y*w+i)*4,g=Math.random()*200+(Math.abs(y-band)<9?55:0);im.data[k]=im.data[k+1]=im.data[k+2]=g;im.data[k+3]=Math.abs(y-band)<9?255:225}
    x.putImageData(im,0,0);
    t-t0<ms?requestAnimationFrame(f):noise.style.display='none';
  })(t0);
}
const vis=e=>e&&e.offsetParent!==null&&e.offsetHeight>0;
function here(){const m=innerHeight*.45,all=$$('main>section').filter(vis);let k=all[0];for(const s of all){if(s.getBoundingClientRect().top<=m)k=s}return k}
function mode(m,push=true){
  if(H.dataset.mode!==m){
    const all=$$('main>section'),i=all.indexOf(here());
    hiss(340);
    H.dataset.mode=m;
    let j=i;while(j>0&&!vis(all[j]))j--;
    H.style.scrollBehavior='auto';
    if(j<=0)scrollTo(0,0);else all[j].scrollIntoView();
    H.style.scrollBehavior='';
    if(push)history.replaceState(null,'',m==='cam'?'#hendikam':location.pathname+location.search);
  }
  $$('.mode button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.set===m));
  $('meta[name=theme-color]').content=m==='cam'?'#000000':'#f6e08a';
}
$$('.mode button').forEach(b=>b.onclick=()=>mode(b.dataset.set));
mode(H.dataset.mode,false);

/* плеер: одно видео, переход по меткам */
const P=$('#player'),VID='fa7cb45b9ccdff74c8589f5f141e2adf',KEY='OhmMfdLBTjaQGvSUks1uIg';
let fr=null,ready=false,want=null;
const tell=(type,data={})=>fr&&fr.contentWindow.postMessage(JSON.stringify({type,data}),'*');
function mark(t){let cur=null;$$('.chap button',P).forEach(b=>{b.removeAttribute('aria-current');if(+b.dataset.play<=t+1)cur=b});cur&&cur.setAttribute('aria-current','true')}
function play(t){
  if(!P.open){P.showModal();D.body.classList.add('lock')}
  seen.forEach(v=>v.pause());mark(t);
  if(fr&&ready){tell('player:setCurrentTime',{time:t});tell('player:play');return}
  want=t;
  if(fr)fr.remove();
  fr=D.createElement('iframe');
  fr.allow='autoplay; fullscreen; encrypted-media; picture-in-picture';fr.allowFullscreen=true;fr.title='Хендикам, 3 сентября 2025';
  fr.src=`https://rutube.ru/play/embed/${VID}/?p=${KEY}&t=${t}`;
  $('.pl-v').append(fr);
}
addEventListener('message',e=>{
  if(!fr||e.source!==fr.contentWindow)return;
  let m;try{m=typeof e.data==='string'?JSON.parse(e.data):e.data}catch{return}
  if(!m||!m.type)return;
  if(m.type==='player:ready'){ready=true;tell('player:play')}
  if(m.type==='player:currentTime'&&m.data){
    ready=true;
    if(want!==null){if(Math.abs(m.data.time-want)>20&&want>0)tell('player:setCurrentTime',{time:want});want=null}
    mark(m.data.time);
  }
});
$$('[data-play]').forEach(b=>b.addEventListener('click',()=>play(+b.dataset.play)));
P.addEventListener('close',()=>{if(fr){fr.remove();fr=null;ready=false}D.body.classList.remove('lock');if(!calm)seen.forEach(v=>v.play().catch(()=>{}))});

/* фото крупно */
const B=$('#box'),bi=$('img',B),ph=$$('.ph');let n=0;
function show(i){n=(i+ph.length)%ph.length;const im=$('img',ph[n]);bi.src=im.currentSrc||im.src;bi.alt=im.alt;const f=new Image();f.src=ph[n].dataset.full;const k=n;f.onload=()=>{if(k===n)bi.src=f.src};[1,-1].forEach(d=>{new Image().src=ph[(n+d+ph.length)%ph.length].dataset.full})}
ph.forEach((b,i)=>b.addEventListener('click',()=>{show(i);B.showModal();D.body.classList.add('lock')}));
$('.prev',B).onclick=()=>show(n-1);$('.next',B).onclick=()=>show(n+1);
B.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(n-1);if(e.key==='ArrowRight')show(n+1)});
let sx=null;
B.addEventListener('touchstart',e=>{sx=e.touches.length===1?e.touches[0].clientX:null},{passive:true});
B.addEventListener('touchend',e=>{if(sx===null)return;const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>45)show(n+(d<0?1:-1));sx=null});
B.addEventListener('close',()=>{D.body.classList.remove('lock');const o=ph[n];if(vis(o)){o.focus({preventScroll:true});const r=o.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)o.scrollIntoView({block:'center'})}});
$$('[data-close]').forEach(b=>b.addEventListener('click',()=>b.closest('dialog').close()));

/* «я дорисую» */
const st=$('#stars'),sv=$('svg',st);
function star(x,y){
  const R=34+Math.random()*40,a0=-Math.PI/2+(Math.random()-.5)*.5,p=[];
  for(let i=0;i<=5;i++){const a=a0+i*4*Math.PI/5,j=i%5?R*(.9+Math.random()*.2):R;p.push((x+Math.cos(a)*j).toFixed(1)+' '+(y+Math.sin(a)*j).toFixed(1))}
  const e=D.createElementNS('http://www.w3.org/2000/svg','path');e.setAttribute('d','M'+p.join('L'));e.setAttribute('pathLength','1');sv.append(e);
  if(sv.children.length>60)sv.firstChild.remove();
}
st.addEventListener('click',e=>{const r=sv.getBoundingClientRect(),k=Math.max(r.width/768,r.height/1024),ox=(r.width-768*k)/2,oy=(r.height-1024*k)/2;star((e.clientX-r.left-ox)/k,(e.clientY-r.top-oy)/k)});
$('#star').onclick=()=>{star(110+Math.random()*550,130+Math.random()*330);const c=st.closest('.sheets');if(c.scrollWidth>c.clientWidth+4)c.scrollTo({left:0,behavior:calm?'auto':'smooth'})};
sv.setAttribute('preserveAspectRatio','xMidYMid slice');
})();
