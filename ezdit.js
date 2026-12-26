/* кнопка-попутчик: едет рядом с курсором, ведёт на другую версию сайта */
(()=>{
const b=document.querySelector('.ezdit');if(!b)return;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,mouse=matchMedia('(hover:hover) and (pointer:fine)').matches;
const side=170;            // дальше этого по горизонтали кнопка подтягивается за курсором
let r=b.offsetWidth/2,x,y,tx,ty,a=0,run=0,over=false;
const lim=(v,m)=>Math.max(r+10,Math.min(m-r-10,v));
const put=()=>{b.style.transform=`translate3d(${x-r}px,${y-r}px,0) rotate(${a}deg)`};
if(mouse&&!calm){
  b.classList.add('free');r=b.offsetWidth/2;x=tx=innerWidth-r-36;y=ty=r+36;put();
  const step=()=>{
    const dx=tx-x,dy=ty-y;x+=dx*.17;y+=dy*.17;a+=(Math.max(-16,Math.min(16,dx*.09+dy*.05))-a)*.2;put();
    if(Math.abs(dx)+Math.abs(dy)+Math.abs(a)>.25)run=requestAnimationFrame(step);else{run=0;a=0;put()}
  };
  const go=()=>{if(!run)run=requestAnimationFrame(step)};
  addEventListener('pointermove',e=>{
    if(e.pointerType!=='mouse'||b.classList.contains('grow'))return;
    const cx=e.clientX,cy=e.clientY;
    over=Math.hypot(cx-x,cy-y)<r+12;
    if(over){tx=x;ty=y;return}                       // курсор на кнопке: стоим, ждём нажатия
    const d=cx-tx;if(Math.abs(d)>side)tx=lim(cx-Math.sign(d)*side,innerWidth);
    if(Math.abs(cx-tx)<r+16&&Math.abs(cy-ty)>r)tx=lim(cx+(cx>innerWidth/2?-1:1)*(r+60),innerWidth);
    ty=lim(cy,innerHeight);go();
  },{passive:true});
  addEventListener('resize',()=>{r=b.offsetWidth/2;tx=lim(tx,innerWidth);ty=lim(ty,innerHeight);go()});
}else if(!calm){
  /* на телефоне курсора нет: кнопка съезжает вслед за прокруткой и возвращается */
  let s=0,v=0,last=scrollY,on=0;
  const spring=()=>{v+=-s*.09;v*=.78;s+=v;b.style.transform=`translate3d(0,${s}px,0) rotate(${s*.12}deg)`;if(Math.abs(s)+Math.abs(v)>.3)on=requestAnimationFrame(spring);else{on=0;b.style.transform=''}};
  addEventListener('scroll',()=>{const d=scrollY-last;last=scrollY;v+=Math.max(-14,Math.min(14,d*.16));s=Math.max(-70,Math.min(44,s));if(!on)on=requestAnimationFrame(spring)},{passive:true});
}
b.addEventListener('click',e=>{
  if(calm||e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;
  e.preventDefault();b.classList.add('grow');setTimeout(()=>{location.href=b.href},330);
});
addEventListener('pageshow',()=>b.classList.remove('grow'));
})();
