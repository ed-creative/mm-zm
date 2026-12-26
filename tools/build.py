import json,html,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; SZ=json.load(open(R+'tools/sizes.json'))
URL=os.environ.get('SITE_URL','https://ed-creative.github.io/mm-zm/')
FILM = ''    # ссылка на фильм Степана Смолякова; пока пусто, строка на сайте не показывается
TEASER=''  # ссылка на тизер
e=html.escape
def cols(s): a,b=s.split('/'); return int(b)-int(a)
def img(i,alt,d='1/13',m='1/7',dt=0,mt=0,cls='',eager=False):
    w,h=SZ[i]; ws=(640,1200,1920) if w>h else (480,960,1500)
    full=d=='bleed'
    dv=100 if full else round(cols(d)/12*92); mv=100 if (full or m=='bleed') else round(cols(m)/6*96)
    st='' if full else f'--d:{d};--m:{"1/7" if m=="bleed" else m};--dt:{dt}vw;--mt:{mt}vw'
    c=' '.join(x for x in ('ph',cls,'bleed' if full else '','mbleed' if m=='bleed' else '') if x)
    return (f'<button class="{c}" style="{st}" data-full="img/{i}-{ws[2]}.webp" aria-label="Открыть фото: {e(alt)}">'
      f'<img src="img/{i}-{ws[1]}.webp" srcset="'+', '.join(f'img/{i}-{x}.webp {x}w' for x in ws)+
      f'" sizes="(min-width:800px) {dv}vw, {mv}vw" width="{w}" height="{h}" alt="{e(alt)}" '+('fetchpriority="high"' if eager else 'loading="lazy" decoding="async"')+'></button>')
def spread(*it): return '<div class="spread">'+''.join(it)+'</div>'
def say(t,who,d='1/6',m='1/7',dt=0,mt=0): return f'<blockquote class="say" style="--d:{d};--m:{m};--dt:{dt}vw;--mt:{mt}vw"><p>«{t}»</p><cite>{who}</cite></blockquote>'
def fact(t,d='1/6',m='1/7',dt=0,mt=0): return f'<p class="fact" style="--d:{d};--m:{m};--dt:{dt}vw;--mt:{mt}vw">{t}</p>'
def tc(s): return f'{s//3600:02d}:{s//60%60:02d}:{s%60:02d}'
def sec(id,title,body,clip=None,jump=None,at=0,pos='50% 50%',cls='',always=False,only=''):
    o=f'<section id="{id}" class="scene {cls} {only}" data-at="{at}">'
    if clip:
        o+=(f'<div class="cam{"" if always else " cam-only"}"><video data-src="cam/{clip}.mp4" poster="cam/{clip}.webp" muted loop playsinline preload="none" style="--pos:{pos}" data-at="{at}"></video>'
            f'<div class="osd"><{"h2" if always else "p"} class="osd-t">{title}</{"h2" if always else "p"}><span class="osd-c" aria-hidden="true">{tc(int(at))}</span><span class="osd-d" aria-hidden="true">03.09.2025</span>'
            f'<button class="osd-b" data-play="{jump}"><i class="tri"></i>Смотреть с {tc(jump)}</button></div></div>')
    if not always:
        o+='<div class="journal-only">'
        o+=f'<header class="head"><h2>{title}</h2>'+(f'<button class="tc" data-play="{jump}" ><i class="tri"></i>Хендикам с {tc(jump)}</button>' if jump is not None else '')+'</header>'
        o+=body+'</div>'
    else: o+=body
    return o+'</section>\n'

S=[]
S.append(sec('utro','Утро',
 img('99','Замира и Максим целуются за кухонным столом','bleed')
 +spread(img('7','Максим готовит кофе','1/6'),img('9','Замира вдыхает запах свечи','7/10','1/4',14),img('1','Максим на кухне','10/13','4/7',2,8))
 +spread(say('Вещи от локального бренда poem.pm и носочки с бантиком от Sandy Liang','Замира','1/6','1/7'))
 +spread(img('33','Замира балансирует на кубе','1/5','1/4',4),img('43','Замира на кубе поднимает букет','5/9','4/7',0,10),img('51','Замира на кубе, Максим рядом','9/13','1/7',8))
 +spread(img('97','Завтрак вдвоём за большим столом','3/13','bleed'))
 +spread(img('27','Максим с камерой в руках','1/5','1/5'),img('79','Замира прыгает на диване','5/9','2/7',10),img('113','Максим отжимается, Замира стоит над ним','9/13','1/7',3)),
 'morning',0,109,'34% 50%'))
S.append(sec('obrazy','Образы',
 img('156','Глаза Замиры крупно','bleed')
 +spread(img('145','Замира надевает серьгу','1/5','1/4'),img('148','Серьга крупно','5/8','4/7',12,12),img('101','Туфли в коробке','9/13','2/7',4))
 +spread(img('165','Фата, завязанная сзади как бандана','1/7'),say('У меня их было две, и вторая завязывалась как бандана','Замира о фате','8/13','1/7',22))
 +spread(img('176','Первый поцелуй в белой комнате','7/12'),say('Он не разрешал, чтобы я вдруг не повлияла на его решения','Замира о примерках Максима','1/6','1/7',-34))
 +spread(img('184','Максим в очках и Замира с букетом смеются','1/8','bleed'),img('188','Замира уходит по коридору','9/13','1/4',18),say('Его пиджак мы сейчас носим поочерёдно','Замира','9/13','4/7',2,8))
 +spread(img('191','У дверей ресторана','2/7'),img('190','Замира кружится с фатой на улице','8/13','2/7',9)),
 'drive',671,671,'30% 50%'))
S.append(sec('sad','Сад',
 spread(img('199','Дерево, белый экран и ряды пуфов в саду','1/7','bleed'),img('304','Пуфы на траве сверху','8/13','1/7',16))
 +spread(img('248','Вышивка М.+З. на льняном полотне','4/10','2/7'))
 +spread(img('268','Длинный стол сверху','1/6','1/7'),img('276','Тарелки с едой','7/10','1/4',11),say('Вопрос „Это про нас?“ был нашим главным ориентиром','Замира','10/13','4/7',11,4))
 +spread(img('200','Замира с букетом на траве','2/6','1/4'),img('215','Замира и Максим под деревьями','8/13','4/7',8,16))
 +spread(img('225','Поцелуй против солнца','1/8','bleed'),img('227','Замира и Максим обнимаются под синим небом','9/13','2/7',24))
))
S.append(sec('ceremoniya','Церемония',
 img('474','Церемония сверху: пара у белого полотна и гости','bleed')
 +spread(img('400','Замира под фатой','1/5','1/4'),img('402','Пара у полотна под деревом','6/13','1/7',6),say('Было много речевых импровизаций и слов любви','Максим','1/5','1/7',-22))
 +spread(img('464','Максим читает свои клятвы','1/7','1/7'),img('470','Максим показывает лист с клятвой','8/13','1/4',12),img('448','Замира вытирает слёзы','2/6','4/7',4,8))
 +spread(img('420','Кольцо во льду на ладони','1/9','bleed'),fact('Кольца заморозили во льду. Гости растапливали его руками.','10/13','1/7',20))
 +img('486','Максим надевает Замире кольцо','bleed')
 +spread(img('488','Кольца на руках','2/6','1/4'),img('494','Первый поцелуй у полотна','7/12','4/7',9,14))
 +spread(img('472','Поцелуй под вышивкой М.+З.','1/8','bleed'),img('484','Максим держит микрофон, Замира вытирает слёзы','9/13','1/4',4),img('502','Замира и Максим идут между гостями','9/13','4/7',2,10))
 +spread(img('510','Объятие с букетом','4/11','1/7')),
 'hug',880,1263,'52% 50%'))

def sheet(inner,cls=''): return f'<div class="sheet {cls}">{inner}</div>'
V=('<section id="klyatvy" class="scene vows" data-at="1174">'
 '<div class="cam cam-only"><video data-src="cam/vow.mp4" poster="cam/vow.webp" muted loop playsinline preload="none" style="--pos:46% 50%" data-at="1174"></video><div class="osd"><p class="osd-t">Клятвы</p><span class="osd-c" aria-hidden="true">00:19:34</span><span class="osd-d" aria-hidden="true">03.09.2025</span><button class="osd-b" data-play="1130"><i class="tri"></i>Смотреть с 00:18:50</button></div></div>'
 '<header class="head"><h2>Клятвы</h2><button class="tc journal-only" data-play="1130" ><i class="tri"></i>Хендикам с 00:18:50</button></header>'
 '<div class="sheets" tabindex="0" role="group" aria-label="Икорная клятва">'
 +sheet('<h3>Икорная клятва</h3><img loading="lazy" src="img/vow-caviar.webp" width="960" height="1280" alt="Замира в кресле с бокалом и бутербродом с икрой">')
 +sheet('<h4>Текст клятвы</h4><p><u>Клянусь:</u> снабжать тебя икрой, пока холестерин не разлучит вас</p>','txt')
 +sheet('<img loading="lazy" src="img/146-1200.webp" srcset="img/146-640.webp 640w, img/146-1200.webp 1200w" sizes="(min-width:800px) 30vw, 78vw" width="1920" height="1280" alt="Два бутерброда с икрой в утро свадьбы">','pic')
 +'</div><div class="sheets" tabindex="0" role="group" aria-label="Подарочковая клятва">'
 +sheet('<h3>Подарочковая клятва</h3><img loading="lazy" src="img/vow-gifts.webp" width="768" height="1024" alt="Замира за праздничным столом с шарами">')
 +sheet('<h3>Подарочковая клятва <small>(сценарий 1)</small></h3><img class="chart" loading="lazy" src="img/chart1.webp" width="900" height="887" alt="График: чем старше невеста, тем больше подарков">')
 +sheet('<h3>Подарочковая клятва <small>(сценарий 2)</small></h3><img class="chart" loading="lazy" src="img/chart2.webp" width="900" height="684" alt="График: возраст невесты выходит на плато, на линии качаются качели, подарки растут">')
 +'</div><div class="sheets" tabindex="0" role="group" aria-label="Отельная клятва">'
 +sheet('<h3>Отельная клятва</h3><div class="stars" id="stars"><img loading="lazy" src="img/vow-hotel.webp" width="768" height="1024" alt="Замира лежит на полу пустой комнаты"><svg viewBox="0 0 768 1024" aria-hidden="true"></svg></div>')
 +sheet('<h4>Текст клятвы</h4><p><u>Клянусь:</u> если не будет хватать звёзд — я дорисую</p><button id="star" class="btn">Дорисовать звезду</button>','txt')
 +'</div></section>\n')
S.append(V)
S.append(sec('tost','Тост за родителей',
 spread(img('534','Семья у полотна с вышивкой','1/10','bleed'),say('Точкой сборки всего праздника была семейность','Максим','10/13','1/7',12))
 +img('614','Гости за длинным столом машут в камеру','bleed')
 +spread(img('766','Замира говорит тост','1/6'),img('744','Максим говорит в микрофон','8/13','1/5',10))
 +spread(img('621','Стол сверху: руки, тарелки, жёлтые цветы','1/8','bleed'),img('820','Танец у полотна с вышивкой, рядом играют на клавишах','9/13','2/7',10)),
 'toast',4995,5023,'30% 50%'))
S.append(sec('dikie','Дикие танцы',
 spread(img('566','Друзья хохочут у полотна, чёрно-белое фото','1/13','bleed'))
 +spread(img('658','Гости тянут руки вверх','1/6','1/4'),img('682','Замира танцует с подругами на траве','7/13','4/7',8,14))
 +spread(say('Было много музыки и танцев — с первых минут нашей свадьбы','Максим','3/11','1/7')),
 'wild',7073,7165,'36% 50%'))
S.append(sec('tanec','Танец М+З',
 spread(img('1005','Синий вечер, дерево и огни сада','1/8','bleed'),img('990','Замира и Максим танцуют','9/13','1/5',20))
 +spread(say('Этот день длился, кажется, целую вечность','Максим','1/6','1/7',8),img('1000','Гости обнимаются в тёплом свете','7/12','1/4'),img('718','Замира и Максим в кресле под фатой','2/6','4/7',-24,14)),
 'mz',8955,8980,'48% 50%','night'))
S.append(sec('karaoke','Караоке под рояль',
 spread(img('1036','Замира поёт с листа вместе с подругами','1/8','bleed'),fact('Пели все, даже родители.','9/13','1/7',30))
 +spread(img('1052','Максим с хендикамом и гостья с листком','1/6','1/4'),img('1062','Максим с хендикамом','7/12','4/7',8,14),)
 +spread(say('У нас была цифровая видеокамера, на которую гости могли снимать друг друга','Максим','2/9','1/7')),
 'karaoke',9510,9567,'58% 50%','night'))
S.append(sec('tort','Торт',
 img('1090','Вся семья перед длинным тортом со свечами','bleed')
 +spread(img('1088','Замира и Максим за тортом','1/6','1/7'),say('Я решила задуть торт уже большой семьёй, всем вместе','Замира','7/12','1/7',12))
 +spread(img('1094','Поцелуй над тортом','6/12','2/7',-14),)
 +spread(img('1112','То, что осталось от торта','1/9','bleed')),
 'cake',10500,10537,'62% 50%','night'))
S.append(sec('tancy','Танцы',
 spread(img('1172','Силуэты в лучах жёлтого света','1/8','bleed'),img('1158','Человек с камерой на штативе в красном свете','9/13','1/4',18))
 +spread(img('1132','Клавиши рояля в темноте','4/13','bleed'))
 +spread(img('1144','Гитара и микрофон в свете прожектора','1/5','4/7'),img('1078','Замира и Максим в кепках танцуют у занавеса','7/12','1/6',6),say('Мы были очень счастливы!','Максим','1/6','1/7',-14)),
 'dance',13670,13737,'60% 50%','night'))
S.append('<p class="ends journal-only">Фотографии здесь заканчиваются. Дальше только хендикам.</p>\n')
S.append(sec('bus','Magic Bus','', 'bus',14400,14432,'50% 50%','night',True))
S.append(sec('yahta','Яхта. 2 день','', 'yacht',15562,15731,'64% 50%','night',True).replace('03.09.2025','04.09.2025'))

CH=[('С самого начала',0),('Церемония',880),('Тост за родителей',4995),('Дикие танцы',7073),('Танец М+З',8955),('Караоке под рояль',9510),('Торт',10500),('Квиз',11070),('Танцы',13670),('Magic Bus',14400),('Яхта. 2 день',15562)]
NAV=[('utro','Утро'),('obrazy','Образы'),('sad','Сад'),('ceremoniya','Церемония'),('klyatvy','Клятвы'),('tost','Тост за родителей'),('dikie','Дикие танцы'),('tanec','Танец М+З'),('karaoke','Караоке под рояль'),('tort','Торт'),('tancy','Танцы'),('bus','Magic Bus'),('yahta','Яхта. 2 день')]
TEAM=[('Фотограф','Татьяна Ананьева'),('Видеограф','Степан Смоляков'),('Организатор','UNIQUEYOU'),('Ведущий','Рома Данилюк'),('Декор и флористика','Ксения Тихоненко, Viktoria Shtremel'),('Макияж и причёска','Юлия Плотникова'),('Платья','perle bridal'),('Костюм жениха','House of Leo'),('Торт','konditer.ka'),('Площадка','MUZE GARDEN'),('Музыка','Евгений Гришков-Эсперов'),('Диджей','Костя Красиков'),('Свет и звук','Виктор LUMIÉRE'),('Автор контента','eldilife.project'),('Координаторы','Endza.events, Михаил Прокопов, Юлия prot_a_senya')]
chap=lambda: ''.join(f'<li><button data-play="{t}"><span>{n}</span><time>{tc(t)}</time></button></li>' for n,t in CH)
films=''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n,u in (('Фильм Степана Смолякова',FILM),('Тизер',TEASER)) if u)
STORY=[('Школа','Замиру обидел мальчик, а я её поддержал, написав сообщение в Mail Агент'),('15 лет','Мы неосознанно переезжали друг за другом в одни и те же города'),('2022','Так мы познакомились во второй раз'),('6 января 2024','Я рассчитывал, что это будет кольцо, но она загадала карьеру')]
story=''.join(f'<li><b>{a}</b><p>«{b}»</p></li>' for a,b in STORY)
page=f'''<!DOCTYPE html>
<html lang="ru" data-mode="journal">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>М+З. 3 сентября 2025</title>
<meta name="description" content="Замира и Максим. Один день в журнале и на хендикаме.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#f6e08a">
<meta property="og:type" content="website"><meta property="og:title" content="Замира и Максим, 3 сентября 2025">
<meta property="og:description" content="Один день в журнале и на хендикаме."><meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/noto-serif-display-cyrillic-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<script>if(location.hash==='#hendikam')document.documentElement.dataset.mode='cam'</script>
</head>
<body>
<main>
<section class="hero" id="top" data-at="0">
  <div class="hero-photo journal-only">{img('bw-234','Замира и Максим целуются, чёрно-белое фото','bleed',eager=True).replace('100vw, 100vw','50vw, 134vw')}</div>
  <div class="hero-panel journal-only">
    <h1>Замира <span>и Максим</span></h1>
    <p class="date">3 сентября 2025</p>
    <blockquote class="say"><p>«Один бесконечный счастливый день ускользающего лета»</p><cite>Максим</cite></blockquote>
    <nav aria-label="Программа дня"><ol>{''.join(f'<li><a href="#{a}">{b}</a></li>' for a,b in NAV)}</ol></nav>
  </div>
  <div class="cam cam-only hero-cam"><video data-src="cam/intro.mp4" poster="cam/intro.webp" muted loop playsinline preload="none" style="--pos:50% 50%"></video>
    <div class="osd"><p class="osd-t">М+З</p><span class="osd-d" aria-hidden="true">03.09.2025</span><span class="osd-c">04 часа 24 минуты</span><button class="osd-b" data-play="0"><i class="tri"></i>Смотреть с начала</button></div></div>
</section>
<section class="story journal-only" id="istoriya"><h2>История пары</h2><ol>{story}</ol><p class="by">Рассказывает Максим. <a href="https://weddywood.ru/m-z-konceptualnaya-svadba/" target="_blank" rel="noopener">Вся история в журнале Weddywood</a></p></section>
<section class="film journal-only" id="tizer"><video controls playsinline preload="none" poster="cam/tizer.webp" width="1280" height="960" src="cam/tizer.mp4"></video><p>Тизер, 45 секунд</p></section>
{''.join(S)}
<section class="finale" id="final" data-at="15843">
  <h2>Весь день целиком</h2>
  <div class="fin">
    <div><h3>Хендикам, 4 часа 24 минуты</h3><ol class="chap">{chap()}</ol></div>
    <div><h3>Фото, фильм и журнал</h3><ul class="links">{films}<li><a href="https://tanya-ananeva.gallery.photo/gallery/m-z-vse-foto/" target="_blank" rel="noopener">Все фотографии</a></li><li><a href="https://weddywood.ru/m-z-konceptualnaya-svadba/" target="_blank" rel="noopener">Статья на Weddywood</a></li></ul></div>
    <div class="team"><h3>Кто делал этот день</h3><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in TEAM)}</dl></div>
  </div>
  <a class="up" href="#top">Наверх, в начало дня</a>
</section>
</main>
<div class="mode" role="group" aria-label="Как смотреть этот день"><button data-set="journal" aria-pressed="true">Журнал</button><button data-set="cam" aria-pressed="false"><i class="rec"></i>Хендикам</button></div>
<a class="ezdit" href="gorko/" aria-label="Горько! Перейти к фильму"><span><img src="gorko/img/gorko.svg" alt="" width="1200" height="560"></span></a>
<canvas id="noise" aria-hidden="true"></canvas>
<dialog id="player" aria-label="Хендикам"><div class="pl"><div class="pl-v"></div><div class="pl-s"><div class="pl-h"><h2>Хендикам</h2><button class="btn" data-close autofocus>Закрыть</button></div><ol class="chap">{chap()}</ol></div></div></dialog>
<dialog id="box" aria-label="Фото"><img alt=""><button class="bx prev" aria-label="Предыдущее фото"></button><button class="bx next" aria-label="Следующее фото"></button><button class="btn" data-close autofocus>Закрыть</button></dialog>
<script src="app.js"></script><script src="ezdit.js"></script>
</body></html>'''
open(R+'index.html','w').write(page)
used={i for i in SZ if f'img/{i}-' in page}; print('photos',len(used),'unused',sorted(set(SZ)-used)); print(len(page)//1024,'KB')
