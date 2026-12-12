# «Шанхай» · проверка v3

GATE: OPEN 47 (rounds used up)

## Результат

Проверенные сценарии SPEC.md работают в Chrome. Код, изображения и шрифт находятся внутри index.html. Внешние запросы нужны при переходе в мессенджеры и карты. share.jpg служит для предпросмотра ссылки. Адрес публикации не задан.

| Проверка | Результат |
|---|---|
| Ракурсы | Восемь отдельных изображений одной модели со светом подиума, созданных ImageGen по образцу v2 и упакованных как WebP. Остальные иллюстрации взяты из v2. |
| Вращение | На 720 углах через 0,5° показан ровно один кадр. Привязка линий сохраняется внутри каждого кадра. Проверен стык 315° → 0° → 45°. |
| Жесты | В Chrome на 375 и 390 px горизонтальный жест менял угол, вертикальный прокручивал страницу. На 1440 px проверены захват и отпускание мыши. Инерция, прерывание, клавиши и пауза прошли тесты. |
| Ширина | Все восемь направлений на 320, 375, 390, 768, 1024 и 1440 px без пересечения точек и горизонтальной прокрутки. Дополнительная проверка вёрстки на 24 ширинах до 1920 px. |
| Эффекты | Canvas не перехватывает ввод. Проверены остановка и возобновление, очистка при сокращении движения. Частота вызовов requestAnimationFrame в тестовом Chrome около 165 Гц на трёх размерах окна без одновременной записи скриншотов. Это измерение на тестовом компьютере, частота отрисовки на реальном телефоне не измерялась. |
| Калькулятор | Цены, цитаты, адрес и ссылки сверены с исходным HTML. Пять работ дают от 46 700 ₽. Одна услуга «Чернение резины» даёт 300 ₽. Проверены отсутствие дублей, пустой заказ и тексты обеих ссылок для трёх классов без отправки сообщений. |
| Ограничения | Дискретный шаг изображения 45°. Угол, инерция, яркость, движение подписей и эффектов непрерывные. Длительности работ в калькуляторе остаются ориентировочными, надбавок за класс нет. |

## Impeccable

| Область | Оценка по критериям аудита |
|---|---|
| Доступность | 3/4. Проверены клавиатура и уменьшение движения. Экранный диктор не проверялся. |
| Производительность | 3/4. Все кадры встроены, включая семь скрытых в начальном положении. |
| Оформление | 3/4. Сохранены Manrope, графит, тёплый акцент и исходные стеклянные элементы. Локальные оттенки остаются вне основной шкалы. |
| Адаптивность | 4/4. На мобильном под сценой доступны четыре пресета и пауза. |
| Целостность | 4/4. Осмотр связан с реальными позициями прайса и заявкой. |
| Всего | 17/20. Экспертная оценка по критериям, отдельная от результатов автоматических проверок. |

Проверка first-viewport подтвердила полную видимость сцены и рабочую кнопку расчёта на 390×844 и 1440×900. Ширина 375 px дополнительно проверена в Chrome при высоте 812 px. Статическая проверка detect отметила семь скрытых изображений и тёплое свечение. Это неиспользуемые в стартовом положении кадры осмотра и заданная в ТЗ подсветка. Все кадры проверены при активации.

Motion-capture дал 24 сигнала о скачках в обычном режиме и 0 в режиме сокращения движения. Проверка дискретной смены изображений и обновлений JavaScript дополнена записью в реальном времени. Инструмент Impeccable не управляет временем requestAnimationFrame и ограничил выборку 160 мс. Сам доворот от 45° до 135° занимает около 349 мс. Независимый ревьюер проверил киноленты, непрерывную запись угла и повторный медленный проход через 0°. Обнаруженные двоение силуэтов и уход точки за контур устранены и проверены повторно. Рецензент SPEC.md подтвердил сохранность расчёта, данных и читаемость UTF-8.

Для дальнейшего улучшения плавности нужны промежуточные кадры сверх восьми текущих. Прежде чем публиковать как портфолио, стоит получить оригинальные фотографии и подтвердить ориентиры длительности у студии.

## design-taste-frontend

Страница студии относится к категории place. Сохранены заданные графит #0B0C0E и янтарный свет #FF6B1A, ракурсы на подиуме и частицы. Текст — короткие пояснения о составе услуг и расчёте. Copy-lint не нашёл ошибок, одно предупреждение относится к восклицательному знаку в подлинном отзыве.

Исключения для автоматического контроля не задавались. Итоговый проход gate до последней корректировки смены кадров оставил 47 замечаний. Шаблон требует целоэкранные секции, единые линии сетки, ограничения для графики и действий, типовой модуль движения и обезличенные контакты. Сохранены оговорённый стиль, четыре точки, динамический передний план, реальный телефон, координаты и компактные секции. На телефоне полоса преимуществ продолжается ниже первого экрана. Ниже приведены все открытые замечания.

Проверка производительности финального файла дала 0 ошибок, 2 предупреждения об отсутствии отложенной загрузки встроенных картинок галереи. Два крупных плана используются и в первом экране. Неудачных сетевых запросов нет.

```text
  FAIL row-gap          div#selection > fieldset:nth-of-type(2) > div.service-list > label.service:nth-of-type(5)   [1440]
       stretched alone across the last row (804px) while the 2 like it above are 396px
  FAIL no-visual        section#price "Прайс-лист"  [1440, 390]
       no picture, effect or mock in this section; a feature section needs a visual
  FAIL copy-actions     div#scene > button.hot:nth-of-type(2) "Химчистка салона"  [1440, 390]
       5 actions in the hero ("Рассчитать стоимость", "Детейлинг кузова", "Химчистка салона", "Премиум-мойка", "Керамика & Полировка"); at most 2
  FAIL tilt             header.mast.wrap > a.brand "ШАНХАЙ"  [1440, 390]
       skewed -9.0°
  FAIL visual-caption   div.wrap > div.gallery > figure:nth-of-type(1) > figcaption "Уход за колёсами"  [1440]
       a figcaption under the picture: "Уход за колёсами"; no caption or description under any image, render or visual (house rule)
  FAIL visual-caption   div.wrap > div.gallery > figure:nth-of-type(2) > figcaption "Химчистка салона"  [1440]
       a figcaption under the picture: "Химчистка салона"; no caption or description under any image, render or visual (house rule)
  FAIL visual-caption   div.wrap > div.gallery > figure:nth-of-type(3) > figcaption "Защита кузова"  [1440]
       a figcaption under the picture: "Защита кузова"; no caption or description under any image, render or visual (house rule)
  FAIL effect-kind      div#scene > canvas.mist  [1440]
       a place page (--type) draws particles: particle code (particles.push(): effects fit tech, gaming and software pages and a product with a technical subject, never a place, shop or service page (house rule)
  FAIL coordinates      section#reviews > div.wrap > a.taglink "49.074381,55.839742"  [1440]
       a link holds map coordinates, in a link (yandex.ru): "49.074381,55.839742"; they point at one building on a map
  FAIL coordinates      div.wrap.visit > div > div.buttons > a.btn.primary "55.839742,49.074381"  [1440]
       a link holds map coordinates, in a link (yandex.ru): "55.839742,49.074381"; they point at one building on a map
  FAIL phone-number     header.mast.wrap > div.head-contact > a.phone "+7 (906) 330-01-36"  [1440]
       a phone number in international format: "+7 (906) 330-01-36"; a visitor can dial it and reach a stranger (and 5 more like it: section#visit > div.wrap.visit > div > div.contact-line, in its aria-label, again here, ...)
  FAIL motion-layer     html[data-motion]  [1440]
       the page marks <html data-motion> but motion.css is not loaded: buttons, links, cards and photos answer nothing on hover
  FAIL section-tile     section#calc "Калькулятор стоимости"  [1440]
       the section is 748px tall (0.83 screens at 1440x900), shorter than the screen: its tile (the screen from its top) shows 748px of it and 152px of the next section, its heading "Наши работы" on screen
  FAIL hero-enter       main#main > section.hero  [1440]
       the hero does not enter on load: no head line setting html.m-enter (motion.md, The hero's entrance)
  FAIL moment-none      (the page)  [1440]
       a place page (--type) deals no moment: every kind carries one, two on a long page (moments.md)
  FAIL section-height   footer "Студия «Шанхай» · КазаньНаверх"  [1440]
       the section is 80px tall (0.1 screens), 820px short of one screen (900px): every section after the hero is one screen or two, 2px either way (SR-2)
  FAIL section-height (screen-short, screen-height) section#price "Прайс-лист Пена + водаот 400 ₽ Чернение "  [1440, 390]
       the section is 405px tall (0.4 screens), 495px short of one screen (900px): every section after the hero is one screen or two, 2px either way (SR-2)
  FAIL section-height (screen-short, screen-height) section#visit "Как заехать Казань, ул. Профессора Мухам"  [1440, 390]
       the section is 411px tall (0.5 screens), 489px short of one screen (900px): every section after the hero is one screen or two, 2px either way (and 3 more like it: "Наши работыИллюстрации у", "Отзывы клиентов4.8 · 77 ", "
  FAIL section-height (screen-short, screen-height) section#works "Наши работыИллюстрации услуг Уход за кол"  [1440]
       the section starts at 1648px, 152px above the screen grid (2 x 900px): sections start on whole screens (and 2 more like it: "Отзывы клиентов4.8 · 77 ", "Студия «Шанхай» · Казань") (SR-2)
  FAIL one-section (neighbour) section#visit > div.wrap.visit > h2 "Как заехать"  [1440, 390]
       the screen at scroll 2700px (stride 3) shows 411px of section 6 and the heading of section 6 whole and the content of 2 sections, over 24px each beside section 5: a screen shows one section (another may peek 8px, 24px WA
  FAIL one-section (neighbour) section#reviews "Отзывы клиентов4.8 · 77 отзывов Персонал"  [1440]
       the screen at scroll 2768px (the top of section 6) shows 409px of section 5 and the content of 3 sections, over 24px each beside section 6: a screen shows one section (another may peek 8px, 24px WARN) (SR-4)
  FAIL one-section (neighbour) section#price > div.wrap > h2 "Прайс-лист"  [1440, 390]
       the screen at scroll 2172px (the top of section 4) shows 405px of section 4 and the heading of section 4 whole and the content of 2 sections, over 24px each beside section 5: a screen shows one section (another may peek 
  FAIL one-heading      section#works > div.wrap > div.section-head > h2 "Наши работы"  [1440]
       headings of two sections show whole on one screen at 13 of 56 scroll positions (23.2%; at scroll 950, 1700, 1850, 1900px), here with "Калькулятор стоимости": at most 3% on a desktop (SR-5)
  FAIL container-edges  header.mast.wrap "ШАНХАЙ КалькуляторПрайсРаботыОтзывыКонта"  [1440]
       the nav's content runs 100px from the left and 85px from the right (read from its outermost blocks: no .wrap): the page's container starts at 72px; 100 and 85px are not one margin (one container, equal margins, 2px eithe
  FAIL container-edges  a.skip "Перейти к содержанию"  [1440]
       a <a> at the top of the page, outside header.nav, main, footer.closing and nav.actionbar (SR-6)
  FAIL container-edges  svg.defs  [1440]
       a <svg> at the top of the page, outside header.nav, main, footer.closing and nav.actionbar (SR-6)
  FAIL container-edges  div.wrap > dl > div:nth-of-type(1) > dt "Пена + вода"  [1440]
       7 text blocks start on a left line at x 642, 570px from the container's left: text starts on the container's left, or on one split line (x 622, 732, 842) (also "Чернение резины", "Химчистка салона", "Полировка") (SR-6)
  FAIL container-edges  div#selection > fieldset:nth-of-type(1) > div.classes > label.option:nth-of-type(1) "Седан  [1440]
       1 text block starts on a left line at x 202, 130px from the container's left: text starts on the container's left, or on one split line (x 622, 732, 842) (SR-6)
  FAIL container-edges  div.service-list > label.service:nth-of-type(5) > span > span.price "от 18 000 ₽"  [1440]
       1 text block starts on a left line at x 132, 60px from the container's left: text starts on the container's left, or on one split line (x 622, 732, 842) (and 2 more like it: x 127, x 97) (SR-6)
  FAIL row-lines        main#main > section.hero > aside.perks.wrap "Уютная комната ожидания Бесплатный кофе "  [1440]
       a row of 2 items: its last item ends at 632px, the container's right line at 1368px (2px either way) (SR-7)
  FAIL split-pair       main#main > section.hero > div.wrap.showroom "ШАНХАЙ • КАЗАНЬ ДЕТЕЙЛИНГ& АВТОМОЙКА От "  [1440]
       the two columns of the split start 58px apart at the top (centred on each other): a split's columns are top-aligned, 8px either way (SR-8)
  FAIL split-pair       section#calc > div.wrap > div.calc-layout "Класс автомобиля Седан Кроссовер Внедоро"  [1440]
       the split's columns are off the page's one pair of lines: its right column starts at x 933, the first split's at 603; its right column starts at x 933, on none of the split lines 732 (k=6) (SR-8)
  FAIL split-pair       section#price > div.wrap "Прайс-лист Пена + водаот 400 ₽ Чернение "  [1440]
       the split's columns are off the page's one pair of lines: its right column starts at x 642, the first split's at 603; its right column starts at x 642, on none of the split lines 732 (k=6) (and 1 more like it: "Как заеха
  FAIL edge-left        section.hero div.viewer "Осмотр на 360°. Тяните машину вл"  [1440]
       starts at x 603.4; the lines are 72 and the column starts
  FAIL edge-left        section.hero div.perk "Бесплатный кофе и Wi-Fi"  [1440]
       starts at x 409.2; the lines are 72 and the column starts
  FAIL edge-left        section.hero a.perk "ул. Профессора Мухамедьярова, 31"  [1440]
       starts at x 1056.4; the lines are 72 and the column starts
  FAIL edge-right       #works figure "Уход за колёсами"  [1440]
       ends at x 490.7; the right line is 1368
  FAIL edge-left        #works figure "Защита кузова"  [1440]
       starts at x 949.3; the lines are 72 and the column starts
  FAIL edge-left        #price dl "Пена + водаот 400 ₽ Чернение рез"  [1440]
       starts at x 642.2; the lines are 72 and the column starts
  FAIL edge-left        #visit div "Казань, ул. Профессора Мухамедья"  [1440]
       starts at x 642.2; the lines are 72 and the column starts
  FAIL edge-left        #visit p.arrival "Въезд во двор за «Агрегат Сервис"  [1440]
       starts at x 642.2; the lines are 72 and the column starts
  FAIL edge-left        footer a "Наверх"  [1440]
       starts at x 1290.9; the lines are 72 and the column starts
  FAIL screen-short (screen-height) #calc section.section "Калькулятор стоимостиВесь прайс "  [1440]
       748px tall; one screen under the nav is 900px
  FAIL neighbour        #calc section.section "Калькулятор стоимостиВесь прайс "  [1440]
       framed, 58px of #works section.section "Наши работыИллюстрации услуг Ухо" shows
  FAIL neighbour        #works section.section "Наши работыИллюстрации услуг Ухо"  [1440]
       framed, 282px of #price section.section "Прайс-лист Пена + водаот 400 ₽ Ч" shows
  FAIL screen-short (screen-height) #reviews section.section "Отзывы клиентов4.8 · 77 отзывов "  [1440]
       600px tall; one screen under the nav is 900px
  FAIL hero-fold        section.hero section.hero "ШАНХАЙ • КАЗАНЬ ДЕТЕЙЛИНГ& АВТОМ"  [390]
       ends at y 1035, past the fold (844): 1.23 screens tall
```
