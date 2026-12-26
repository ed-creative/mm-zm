# М+З

Сайт одного дня: 3 сентября 2025. Одна страница без сборщиков, живёт на GitHub Pages.

- `index.html`, `style.css`, `app.js`: сам сайт
- `img/`: 71 фото в трёх размерах и листы клятв
- `cam/`: короткие фрагменты хендикама и тизер; полное видео играет с Rutube
- `tools/build.py`: собирает `index.html`

Добавить фильм: впишите ссылку в строку `FILM = ''` в `tools/build.py`, запустите `python3 tools/build.py` и закоммитьте `index.html`.

Сайт публикуется из ветки `gh-pages`: `git push origin main main:gh-pages`.

## Вторая версия: `gorko/`

Свадебный фильм на две минуты из хендикама, https://ed-creative.github.io/mm-zm/gorko/

- `film.mp4` для компьютера, `film-s.mp4` для телефона
- реплики, подписи и цитаты правятся в `tools/gorko.py`, затем `python3 tools/gorko.py`
- `../ezdit.js`: кнопка, которая едет рядом с курсором и ведёт на другую версию, общая для обеих
- `gorko.css`, `gorko.js`: вид и кнопка «Горько!»
