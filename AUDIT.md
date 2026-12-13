GATE: OPEN 60 (rounds used up)

# Шанхай · приёмка v5

Проверен локальный index.html в Chrome. На первом экране пользователь может осмотреть автомобиль, выбрать зону и перейти к расчёту. Использованы design-taste-frontend, Impeccable и design-motion-principles. Экспертная оценка — 17 из 20. Критических и блокирующих дефектов в проверенных сценариях не обнаружено.

## Проверки и правки

- На 24 ширинах от 320 до 1920 px проверены границы страницы и компоновка. На 375 и 390 px в эмуляции Chrome проверены касания, инерция, передача вертикального жеста браузеру, сброс увеличения, пауза, выбор зоны и переход к расчёту. Горизонтальной прокрутки страницы нет. На 1440 px повторены сценарии с мышью, проверены положение курсора и затухание следа.
- Первый экран Impeccable на 390 × 844 и 1440 × 900 целиком показывает интерактивную сцену и основную кнопку. Клик по ней работает. Нижние сведения первого раздела на телефоне видны при прокрутке.
- Сверены исходные цены, цитаты, адрес и ссылки. Проверены три класса авто, четыре точки, четыре пресета, добавление без повторов, сброс и пересчёт. Пример с двумя услугами даёт 33 000 ₽. Тексты заявок в WhatsApp и Telegram проверены по ссылкам без отправки.
- Интро завершается примерно за 2,57 с. Проверены пропуск и режим сокращённого движения. В нём Impeccable не зарегистрировал анимаций. Для обычного режима выборка отметила 43 резких начала или окончания. Выборка с интервалом 200 мс не воспроизводит все промежуточные кадры canvas и JS. Непрерывность инерции и изменение масштаба дополнительно проверены событиями ввода в браузере. Стабильные 60 FPS на физическом телефоне не проверялись.
- По итогам независимого ревью ограничены наклоны и смещение, добавлен сброс приближения, уточнено выделение диска, исправлены отключение курсора и доступность суммы. Увеличены внутренние отступы. Сохранены светлые прайс и отзывы, стеклянные элементы и неон.
- Независимую проверку по SPEC.md выполнил Gemini 4 Hydrogen High в отдельном диалоге Antigravity. Дополнительную проверку выполнил рецензент Codex. Для кода инерции использован другой диалог Hydrogen. У локального Antigravity не подтверждён совместимый /v1/models, поэтому в профилях указаны инструкции для работы через приложение и сохранены доступные модели координаторов.

## Что осталось

- P2. Проверка производительности дала 0 ошибок и 1 предупреждение. На мобильном используется изображение с запасом разрешения для приближения. Сдвиг макета 0, неудачных запросов 0. На реальных маломощных устройствах стоит проверить время декодирования и частоту кадров.
- P3. Статический анализ Impeccable отметил одно свечение при выборе диска. Оно показывает выбранную область. Проверка текста отметила восклицательный знак в исходном отзыве. Цитата сохранена дословно.
- Проверка design-taste-frontend за три прохода дала 62, 62 и 60 замечаний. Ни одно не скрыто. В числе замечаний наклон колец, выход декоративных элементов за границы соседних слоёв, число действий, высота разделов, телефон и координаты. Пол и подвижный блик не являются контейнерами для кнопок. Указанные выходы за их края проверены отдельно от прокрутки страницы. Требования к заданной композиции, содержимому и эффектам сохранены. Ниже записан весь список последнего прохода.

## Замечания design-taste-frontend

```text
  FAIL spill            div.bay > div.stage > div.track > div.rotor:nth-of-type(1)  [1440]
       runs 99px past the left edge of the panel it sits on (div#scene > div.bay > div.stage) (and 1 more like it: div.rotor.inner)
  FAIL spill            div#scene > svg.wires  [1440, 390]
       runs 227px past the right edge of the panel it sits on (div.bay > div.machine > div.light-mask > div.beam)
  FAIL spill            div#scene > button.hot:nth-of-type(3) "Премиум-мойка"  [1440, 390]
       runs 14px past the top edge of the panel it sits on (main#main > section.hero > div.horizon > div.floor)
  FAIL spill            div#scene > button.hot:nth-of-type(4) "Керамика & Полировка"  [1440, 390]
       runs 150px past the right edge of the panel it sits on (div.bay > div.machine > div.light-mask > div.beam)
  FAIL row-gap          div#selection > fieldset:nth-of-type(2) > div.service-list > label.service:nth-of-type(5)   [1440]
       stretched alone across the last row (804px) while the 2 like it above are 396px
  FAIL no-visual        section#price "Прайс-лист"  [1440, 390]
       no picture, effect or mock in this section; a feature section needs a visual
  FAIL text-only        section#reviews "Отзывы клиентов"  [1440, 390]
       the quote section is only text: no picture, icon, mock or effect in it
  FAIL copy-actions     div#scene > button.hot:nth-of-type(2) "Химчистка салона"  [1440, 390]
       5 actions in the hero ("Рассчитать стоимость", "Детейлинг кузова", "Химчистка салона", "Премиум-мойка", "Керамика & Полировка"); at most 2
  FAIL tilt             div.bay > div.stage > div.track > div.rotor:nth-of-type(1)  [1440, 390]
       rotated 73.3°
  FAIL tilt             div.bay > div.stage > div.track > div.rotor.inner  [1440, 390]
       rotated -34.2°
  FAIL tilt             main#main > section.hero > div.horizon > div.floor  [1440, 390]
       turned in 3D
  FAIL visual-caption   div.wrap > div.gallery > figure:nth-of-type(1) > figcaption "Уход за колёсами"  [1440]
       a figcaption under the picture: "Уход за колёсами"; no caption or description under any image, render or visual (house rule)
  FAIL visual-caption   div.wrap > div.gallery > figure:nth-of-type(2) > figcaption "Химчистка салона"  [1440]
       a figcaption under the picture: "Химчистка салона"; no caption or description under any image, render or visual (house rule)
  FAIL visual-caption   div.wrap > div.gallery > figure:nth-of-type(3) > figcaption "Защита кузова"  [1440]
       a figcaption under the picture: "Защита кузова"; no caption or description under any image, render or visual (house rule)
  FAIL effect-kind      canvas.katana-trail  [1440]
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
  FAIL hero-screen      main#main > section.hero > div.sky  [1440]
       the <div> ends at 900px, below the hero's content line at 876px (the 900px screen less 24px) (SR-1)
  FAIL section-height   footer "Студия «Шанхай» · КазаньНаверх"  [1440]
       the section is 80px tall (0.1 screens), 820px short of one screen (900px): every section after the hero is one screen or two, 2px either way (SR-2)
  FAIL section-height (screen-short, screen-height) section#visit "Как заехать Казань, ул. Профессора Мухам"  [1440, 390]
       the section is 411px tall (0.5 screens), 489px short of one screen (900px): every section after the hero is one screen or two, 2px either way (SR-2)
  FAIL section-height (screen-short, screen-height) section#price "Прайс-лист Пена + водаот 400 ₽ Чернение "  [1440, 390]
       the section is 490px tall (0.5 screens), 410px short of one screen (900px): every section after the hero is one screen or two, 2px either way (and 3 more like it: "Наши работыИллюстрации у", "Отзывы клиентов4.8 · 77 ", "
  FAIL section-height (screen-short, screen-height) section#works "Наши работыИллюстрации услуг Уход за кол"  [1440]
       the section starts at 1648px, 152px above the screen grid (2 x 900px): sections start on whole screens (and 2 more like it: "Студия «Шанхай» · Казань", "Отзывы клиентов4.8 · 77 ") (SR-2)
  FAIL one-section (neighbour) section#reviews > div.wrap > div.section-head > h2 "Отзывы клиентов"  [1440]
       the screen at scroll 2234px (the top of section 4) shows 410px of section 5 and the heading of section 5 whole and the content of 2 sections, over 24px each beside section 4: a screen shows one section (another may peek
  FAIL one-section (neighbour) section#price "Прайс-лист Пена + водаот 400 ₽ Чернение "  [1440, 390]
       the screen at scroll 1648px (the top of section 3) shows 314px of section 4 and the content of 2 sections, over 24px each beside section 3: a screen shows one section (another may peek 8px, 24px WARN) (and 3 more like it
  FAIL one-heading      section#works > div.wrap > div.section-head > h2 "Наши работы"  [1440]
       headings of two sections show whole on one screen at 10 of 59 scroll positions (16.9%; at scroll 950, 2000, 2050, 2100px), here with "Калькулятор стоимости": at most 3% on a desktop (SR-5)
  FAIL container-edges  header.mast.wrap "ШАНХАЙ КалькуляторПрайсРаботыОтзывыКонта"  [1440]
       the nav's content runs 103px from the left and 85px from the right (read from its outermost blocks: no .wrap): the page's container starts at 72px; 103 and 85px are not one margin (one container, equal margins, 2px eithe
  FAIL container-edges  a.skip "Перейти к содержанию"  [1440]
       a <a> at the top of the page, outside header.nav, main, footer.closing and nav.actionbar (SR-6)
  FAIL container-edges  svg.defs  [1440]
       a <svg> at the top of the page, outside header.nav, main, footer.closing and nav.actionbar (and 8 more like it: "ШАНХАЙ КалькуляторПрайсР", "Студия «Шанхай» · Казань", "ШАНХАЙ • КАЗАНЬ ДЕТЕЙЛИН") (SR-6)
  FAIL container-edges  main#main > section.hero > div.sky  [1440]
       the <div> runs 0-1440px, outside the container lines of section 1 at 72-1368px: full width is for background layers and grounds only (SR-6)
  FAIL container-edges  div.wrap > dl > div:nth-of-type(1) > dt "Пена + вода"  [1440]
       7 text blocks start on a left line at x 642, 570px from the container's left: text starts on the container's left, or on one split line (x 622, 732, 842) (also "Чернение резины", "Химчистка салона", "Полировка") (SR-6)
  FAIL container-edges  div#selection > fieldset:nth-of-type(1) > div.classes > label.option:nth-of-type(1) "Седан  [1440]
       1 text block starts on a left line at x 202, 130px from the container's left: text starts on the container's left, or on one split line (x 622, 732, 842) (and 3 more like it: x 132, x 127, x 97) (SR-6)
  FAIL container-edges  main#main > section.hero > div.horizon > div.floor  [1440]
       a box over half the container wide runs 216-1440px, not on the container's lines at 72-1368px (and 1 more like it: main#main > section.hero > div.sky) (SR-6)
  FAIL row-lines        main#main > section.hero > aside.perks.wrap "Уютная комната ожидания Бесплатный кофе "  [1440]
       a row of 2 items: its last item ends at 632px, the container's right line at 1368px (2px either way) (SR-7)
  FAIL row-lines        main#main > section.hero > div.sky  [1440]
       the <div> ends at 1440px, past the container's right line at 1368px (SR-7)
  FAIL split-pair       main#main > section.hero > div.wrap.showroom "ШАНХАЙ • КАЗАНЬ ДЕТЕЙЛИНГ& АВТОМОЙКА От "  [1440]
       the two columns of the split start 64px apart at the top: a split's columns are top-aligned, 8px either way (SR-8)
  FAIL split-pair       section#calc > div.wrap > div.calc-layout "Класс автомобиля Седан Кроссовер Внедоро"  [1440]
       the split's columns are off the page's one pair of lines: its right column starts at x 933, the first split's at 603; its right column starts at x 933, on none of the split lines 732 (k=6) (SR-8)
  FAIL split-pair       section#price > div.wrap "Прайс-лист Пена + водаот 400 ₽ Чернение "  [1440]
       the split's columns are off the page's one pair of lines: its right column starts at x 642, the first split's at 603; its right column starts at x 642, on none of the split lines 732 (k=6) (and 1 more like it: "Как заеха
  FAIL spill            div#scene > div.bay > div.machine > img "img: Серебристый Porsche 911 в свете фио"  [390]
       runs 118px past the top edge of the panel it sits on (main#main > section.hero > div.horizon > div.floor)
  FAIL spill            div.bay > div.machine > div.light-mask > div.beam  [390]
       runs 118px past the top edge of the panel it sits on (main#main > section.hero > div.horizon > div.floor)
  FAIL centre-axis      div.wrap.showroom > div.viewer > div.controls > div.orbit "Тяните для осмотра"  [390]
       centred text 15px right of the middle of its page (210px against 195px)
  FAIL edge-left        section.hero div.viewer "Тяните влево и вправо или исполь"  [1440]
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
       framed, 57px of #works section.section "Наши работыИллюстрации услуг Ухо" shows
  FAIL neighbour        #works section.section "Наши работыИллюстрации услуг Ухо"  [1440]
       framed, 220px of #price section.section "Прайс-лист Пена + водаот 400 ₽ Ч" shows
  FAIL screen-short (screen-height) #reviews section.section "Отзывы клиентов4.8 · 77 отзывов "  [1440]
       602px tall; one screen under the nav is 900px
  FAIL neighbour        #visit section.section "Как заехать Казань, ул. Профессо"  [1440, 390]
       framed, 80px of the footer shows
  FAIL hero-fold        section.hero section.hero "ШАНХАЙ • КАЗАНЬ ДЕТЕЙЛИНГ& АВТОМ"  [390]
       ends at y 1034, past the fold (844): 1.23 screens tall
```
