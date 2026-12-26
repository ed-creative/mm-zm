# М+З

Сайт одного дня: 3 сентября 2025. Одна страница без сборщиков, живёт на GitHub Pages.

- `index.html`, `style.css`, `app.js`: сам сайт
- `img/`: 71 фото в трёх размерах и листы клятв
- `cam/`: короткие фрагменты хендикама и тизер; полное видео играет с Rutube
- `tools/build.py`: собирает `index.html`

Добавить фильм: впишите ссылку в строку `FILM = ''` в `tools/build.py`, запустите `python3 tools/build.py` и закоммитьте `index.html`.

Сайт публикуется из ветки `gh-pages`: `git push origin main main:gh-pages`.
