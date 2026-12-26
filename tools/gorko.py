import json,os,html
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/gorko/'; J=json.load(open(R+'map.json')); M=J['map']
def ft(s):  # секунда хендикама -> секунда фильма
    for n,a,b,sa,sb,p in M:
        if sb and sa-.01<=s<=sb+.01: return round(a+s-sa,2)
    raise SystemExit(f'нет в фильме: {s}')
seg=lambda n:[m for m in M if m[0]==n][0]
SUB=[(672.8,674.0,'Слышишь меня?'),(681.8,683.4,'Потомки, привет!'),(684.3,686.2,'Едем жениться.'),
(24.9,27.9,'Это сумка для наших денег. Будущих.'),(152.9,155.3,'Ну что, девять двадцать.'),(156.7,159.5,'Через шесть часов свадьба. Что-нибудь скажешь?'),(163.6,166.0,'Понял, иду в магазин.'),
(228.5,230.65,'Потомки будут смотреть и думать: жидкий утюг?'),(230.7,233.0,'Ого, технологии!'),(654.9,657.0,'Что чувствуешь, Замира?'),(657.8,660.25,'Заложенность носа.'),(698.6,701.6,'Только носик не дышит.'),
(1122.0,1125.3,'Но любую клятву мне, как финансисту,'),(1125.35,1127.35,'нужно скрепить небольшим договором.'),(1161.3,1163.2,'Я клянусь тебе'),(1164.6,1166.1,'снабжать тебя икрой,'),(1166.15,1169.0,'пока холестерин не разлучит вас.'),
(1246.4,1247.9,'Я тебе клянусь:'),(1247.95,1250.6,'если не будет хватать звёзд, я дорисую.'),(1686.9,1690.4,'Я объявляю вас мужем и женой.'),
(1879.9,1880.75,'Ты плакал?'),(1880.8,1883.0,'Я плакал. Четыре раза.'),(3752.2,3754.1,'Давай типа: сколько денег подарить?'),(3754.15,3755.2,'Но не давай.'),(3756.1,3761.0,'Прочитали ли вы туториал по поздравлениям?'),
(4341.9,4348.6,'Остановиться не могу! Остановиться не могу!'),(4414.0,4417.2,'Надо деньги в конверт положить!'),(4417.5,4420.8,'Какие деньги? Я же работаю.'),
(5213.4,5215.1,'А мама сказала: «Замира, я всё придумала!'),(5215.9,5218.4,'Ты уходишь в декрет!»'),(9179.4,9180.65,'Ребят, это что за кадр?'),(9180.7,9182.5,'Я в [пик], если честно.'),
(14535.8,14538.7,'Буду петь сегодня как Кобзон!'),(14538.9,14542.6,'Буду я встречать друзей…'),(15551.1,15553.0,'А я не знаю, как выключить камеру.'),(15554.5,15556.3,'Да ладно. Я знаю. Я просто не хочу.'),(15556.35,15560.9,'Я не хочу заканчивать этот праздник.'),
(15612.4,15616.2,'Из бухты-барахты отправились яхты.'),(15803.4,15805.4,'А мне нужно… мне нужно…'),(15805.5,15808.0,'камеру сдать. Просто.')]
T=[[ft(a),ft(b),t] for a,b,t in SUB]
NAME=[(699.2,701.6,'Невеста'),(1126.1,1127.35,'Жених'),(3752.3,3755.2,'Пресса'),(4342.3,4346.5,'Дикие танцы'),(13738.6,13743.4,'Танцы'),(14539,14542.6,'Magic Bus'),(15612.8,15616.2,'Яхта. 2 день')]
N=[[ft(a),ft(b),t] for a,b,t in NAME]
C=[[seg('FREEZEtitle')[1]+.12,seg('FREEZEtitle')[2],'gorko','Замира и Максим','в свадебном фильме'],[ft(1692.4),ft(1694.9),'gorkoq','','а никто не крикнул'],[seg('FREEZEend')[1]+.1,seg('FREEZEend')[2],'konec','','']]
data=json.dumps({'sub':T,'name':N,'card':C,'cut':[m[1] for i,m in enumerate(M) if not(m[0]=='poto' and M[i-1][0]=='poto')],'pos':J['pos'],'yacht':[seg('yahta')[1],seg('FREEZEend')[2]],'len':M[-1][2]},ensure_ascii=False)
KISS=['img/k-tizer.webp','../img/99-1920.webp','img/k-avto.webp','../img/176-1500.webp','../img/225-1500.webp','../img/bw-234-1500.webp','img/k-klyatva.webp','img/k-ceremoniya.webp','../img/472-1500.webp','../img/494-1500.webp','../img/718-1500.webp','../img/1094-1500.webp']
# где на кадре губы: x, y, приближение
FOC=[(.40,.52,1),(.497,.575,1.9),(.50,.45,1),(.54,.205,1),(.51,.365,1.1),(.37,.52,1),(.575,.29,1.7),(.66,.21,1.8),(.555,.53,1.15),(.47,.37,1.4),(.53,.42,1),(.52,.26,1.1)]
svg={k:open(R+f'img/{k}.svg').read() for k in('gorko','gorkoq','konec')}
cast=[('zhenih','Жених','Любую клятву мне, как финансисту, нужно скрепить небольшим договором',1122.0,564,1128),('nevesta','Невеста','Твой тревожный перфекционист и максималист. От слова „Максим“',654.8,805,1128),
('ikra','Икра','Снабжать тебя икрой, пока холестерин не разлучит вас',1161.3,828,788),('sumka','Сумка','Для наших денег. Будущих',24.8,800,640)]
URL='https://ed-creative.github.io/mm-zm/gorko/'
page=f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Горько! Замира и Максим</title><meta name="description" content="Свадебный фильм на две минуты. Снято на хендикам."><meta name="robots" content="noindex"><meta name="theme-color" content="#5a000c">
<meta property="og:type" content="website"><meta property="og:title" content="Горько! Замира и Максим"><meta property="og:description" content="Свадебный фильм на две минуты. Снято на хендикам."><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}img/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../icon.svg" type="image/svg+xml"><link rel="preload" as="image" href="img/para.webp"><link rel="stylesheet" href="gorko.css"></head><body>
<main>
<section class="kino" id="kino">
  <div class="poster">
    <img class="rays" src="img/luchi.webp" alt="" width="1500" height="1680">
    <p class="who">Замира и Максим</p>
    <h1 class="logo">{svg['gorko']}</h1>
    <img class="para" src="img/para.webp" width="1240" height="1430" alt="Замира и Максим стоят, держась за руки, с каменными лицами">
    <button class="go" id="go"><i></i>Смотреть фильм, 2 минуты</button>
    <nav class="tuda" aria-label="Другие версии"><a href="../">Журнал</a><a href="../#hendikam">Хендикам</a></nav>
  </div>
  <div class="intro" id="intro" aria-hidden="true"><img src="../img/bw-234-960.webp" alt=""><p>Замира<br>и Максим</p></div>
  <div class="film" id="film" hidden>
    <video id="v" playsinline preload="none" poster="img/k-avto.webp"></video>
    <p class="stamp" aria-hidden="true">03.09.2025</p>
    <p class="name" aria-hidden="true"></p>
    <div class="card" aria-hidden="true"></div>
    <p class="sub" aria-live="off"></p>
    <button class="hop back" aria-label="Предыдущая сцена"></button><button class="hop fwd" aria-label="Следующая сцена"></button>
    <div class="bar"><i></i></div>
    <div class="ctl"><button id="snd" aria-pressed="true">Звук есть</button><button id="cls">Закрыть</button></div>
  </div>
</section>
<section class="gor" id="gor">
  <div class="kiss" aria-hidden="true">{''.join(f'<img data-src="{k}" alt="" data-f="{f[0]},{f[1]},{f[2]}">' for k,f in zip(KISS,FOC))}</div>
  <h2>За 4 часа 24 минуты никто не крикнул «Горько!». Исправьте.</h2>
  <p class="cnt" aria-live="polite"></p>
  <button class="knob" id="knob" aria-label="Горько! Держите, пока целуются"><span>{svg['gorko'].replace('gorkop','knobp').replace('gorkog','knobg')}</span></button>
  <p class="hint" id="hint">Держите, пока целуются</p>
</section>
<section class="cast"><h2>В ролях</h2><ul>{''.join(f'<li class="{i}"><button data-at="{ft(t)}" aria-label="{n}: посмотреть сцену"><img src="img/{i}.webp" width="{w}" height="{h}" alt="" loading="lazy"></button><h3>{n}</h3><p>«{q}»</p></li>' for i,n,q,t,w,h in cast)}</ul></section>
<section class="end"><img src="img/bukety.webp" alt="Максим уходит в ночь с двумя букетами на плече" width="1280" height="720" loading="lazy"><div><h2>«Я не хочу заканчивать этот праздник»</h2><ul><li><a href="https://rutube.ru/video/private/fa7cb45b9ccdff74c8589f5f141e2adf/?p=OhmMfdLBTjaQGvSUks1uIg" target="_blank" rel="noopener">Весь хендикам, 4 часа 24 минуты</a></li><li><a href="../">Та же свадьба, но в журнале</a></li></ul></div></section>
</main>
<a class="ezdit" href="../" aria-label="Перейти в журнал"><span>Журнал</span></a>
<audio id="krik" src="krik.m4a" loop preload="none"></audio>
<script>window.F={data};window.CARDS={json.dumps({'gorko':svg['gorko'].replace('gorkop','c1p').replace('gorkog','c1g'),'gorkoq':svg['gorkoq'],'konec':svg['konec']},ensure_ascii=False)}</script><script src="gorko.js"></script><script src="../ezdit.js"></script></body></html>'''
open(R+'index.html','w').write(page); print(len(page)//1024,'KB',len(T),'реплик')
