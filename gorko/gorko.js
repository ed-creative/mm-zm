(()=>{
const D=document,$=s=>D.querySelector(s),$$=s=>[...D.querySelectorAll(s)],F=window.F;
/* фильм: одно видео, поверх него титры */
const film=$('#film'),v=$('#v'),sub=$('.sub'),nm=$('.name'),card=$('.card'),bar=$('.bar i'),st=$('.stamp'),cuts=F.cut;
let raf=0,ls='',ln='',lc=null;
const at=(a,t)=>a.find(x=>t>=x[0]&&t<x[1]);
const bam=e=>{e.classList.remove('in');void e.offsetWidth;e.classList.add('in')};
function draw(){
  const t=v.currentTime,s=at(F.sub,t),n=at(F.name,t),c=at(F.card,t);
  const sx=s?s[2]:'';if(sx!==ls){ls=sx;sub.innerHTML='';if(sx){const e=D.createElement('span');sx.split(' ').forEach((w,i)=>{if(i)e.append(' ');if(w.includes('-')){const n=D.createElement('i');n.textContent=w;e.append(n)}else e.append(w)});sub.append(e)}}
  const nx=n?n[2]:'';if(nx!==ln){nm.textContent=ln=nx;nx?bam(nm):nm.classList.remove('in')}
  if(c!==lc){lc=c;film.classList.toggle('carded',!!c);if(c){card.innerHTML=(c[3]?`<b>${c[3]}</b>`:'')+CARDS[c[2]]+(c[4]?`<b>${c[4]}</b>`:'');bam(card)}else{card.classList.remove('in');card.innerHTML=''}}
  let k=0;while(k<F.pos.length-1&&F.pos[k+1][0]<=t+.02)k++;
  v.style.objectPosition=F.pos[k][1]+'% 50%';
  st.textContent=t>=F.yacht[0]?'04.09.2025':'03.09.2025';
  bar.style.width=t/F.len*100+'%';
  if(!film.hidden)raf=requestAnimationFrame(draw);
}
function open(t=0){
  if(!v.src)v.src=Math.min(innerWidth,innerHeight)*Math.min(devicePixelRatio,2)<900&&innerWidth<900?'film-s.mp4':'film.mp4';
  film.hidden=false;D.body.classList.add('on');scrollTo(0,0);
  const go=()=>{v.currentTime=t};v.readyState?go():v.addEventListener('loadedmetadata',go,{once:true});
  v.play().catch(()=>{v.muted=true;snd();v.play().catch(()=>{})});
  cancelAnimationFrame(raf);draw();$('#cls').focus({preventScroll:true});
  D.documentElement.requestFullscreen&&0;
}
function close(next){v.pause();film.hidden=true;D.body.classList.remove('on');cancelAnimationFrame(raf);(next?$('#gor'):$('#kino')).scrollIntoView({behavior:next?'smooth':'auto'});if(!next)$('#go').focus({preventScroll:true})}
function snd(){const b=$('#snd');b.textContent=v.muted?'Без звука':'Звук есть';b.setAttribute('aria-pressed',!v.muted)}
function hop(d){const t=v.currentTime;let k=0;while(k<cuts.length-1&&cuts[k+1]<=t+.05)k++;if(d<0&&t-cuts[k]>1.2)d=0;const j=k+d;if(j>=cuts.length)return close(true);v.currentTime=cuts[Math.max(0,j)]+.02;v.play().catch(()=>{})}
$('#go').onclick=()=>open(0);$('#cls').onclick=()=>close(false);$('#snd').onclick=()=>{v.muted=!v.muted;snd()};
$('.back').onclick=()=>hop(-1);$('.fwd').onclick=()=>hop(1);
v.onclick=()=>v.paused?v.play():v.pause();v.onended=()=>close(true);
addEventListener('keydown',e=>{if(film.hidden)return;if(e.key==='Escape')close(false);if(e.key==='ArrowRight')hop(1);if(e.key==='ArrowLeft')hop(-1);if(e.key===' '&&e.target.tagName!=='BUTTON'){e.preventDefault();v.onclick()}});
$$('.cast button').forEach(b=>b.onclick=()=>open(+b.dataset.at));

/* держите, пока целуются */
const W=['Раз','Два','Три','Четыре','Пять','Шесть','Семь','Восемь','Девять','Десять','Одиннадцать','Двенадцать'];
const gor=$('#gor'),knob=$('#knob'),im=$$('.kiss img'),cnt=$('.cnt'),hint=$('#hint'),kr=$('#krik');
let tm=0,n=0,best=0;
const word=k=>W[k-1]||String(k);
const sec=k=>k+' '+(k%10===1&&k%100!==11?'секунду':[2,3,4].includes(k%10)&&![12,13,14].includes(k%100)?'секунды':'секунд');
const load=()=>im.forEach(i=>{if(!i.src){i.onload=()=>fit(i);i.src=i.dataset.src}});
/* губы всегда в одной точке экрана, между счётом и кнопкой */
function fit(i){if(!i.naturalWidth)return;const [x,y,z]=i.dataset.f.split(',').map(Number),V=gor.clientWidth,H=gor.clientHeight,a=i.naturalWidth/i.naturalHeight,tx=.5,ty=V>H?.46:.45;
  let w=Math.max(V,H*a)*z,h=w/a;const need=(f,t,L)=>Math.max(t*L/f,(1-t)*L/(1-f));w=Math.max(w,Math.min(need(x,tx,V),w*1.35),Math.min(need(y,ty,H)*a,w*1.35));h=w/a;
  const cl=(p,L,S)=>Math.min(0,Math.max(L-S,p));const l=cl(tx*V-x*w,V,w),t=cl(ty*H-y*h,H,h);i.style.cssText=`width:${w}px;height:${h}px;left:${l}px;top:${t}px;transform-origin:${x*100}% ${y*100}%`}
addEventListener('resize',()=>im.forEach(fit));
new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){load();o.disconnect()}},{rootMargin:'100% 0px'}).observe(gor);
im[0].classList.add('a');
new IntersectionObserver(e=>{const z=$('.ezdit');z&&z.classList.toggle('up',e[0].isIntersecting)},{threshold:.45}).observe(gor);
function step(){im.forEach(i=>i.classList.remove('a'));const i=im[n%im.length];void i.offsetWidth;i.classList.add('a');n++;cnt.textContent=word(n);cnt.style.fontSize=word(n).length>7?'min(15.5vw,170px)':'';bam(cnt);navigator.vibrate&&navigator.vibrate(35)}
function down(){if(tm)return;load();n=0;gor.classList.add('hold');hint.textContent='Ещё, ещё!';kr.currentTime=0;kr.volume=1;kr.play().catch(()=>{});step();tm=setInterval(step,900)}
function up(){if(!tm)return;clearInterval(tm);tm=0;gor.classList.remove('hold');kr.pause();cnt.textContent='';best=Math.max(best,n);hint.textContent=`Целовались ${sec(n)}. `+(n<best?`Рекорд: ${best}`:'Можно дольше')}
knob.addEventListener('pointerdown',e=>{e.preventDefault();knob.setPointerCapture&&knob.setPointerCapture(e.pointerId);down()});
['pointerup','pointercancel','lostpointercapture'].forEach(t=>knob.addEventListener(t,up));
knob.addEventListener('contextmenu',e=>e.preventDefault());
knob.addEventListener('keydown',e=>{if((e.key===' '||e.key==='Enter')&&!e.repeat){e.preventDefault();down()}});knob.addEventListener('keyup',up);knob.addEventListener('blur',up);
D.addEventListener('visibilitychange',()=>{if(D.hidden){up();if(!film.hidden)v.pause()}});
$('#intro').addEventListener('animationend',e=>e.currentTarget.remove());
})();
