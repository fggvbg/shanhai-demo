# Проверка страницы «Шанхай»

## Impeccable

| Проверка | Баллы | Наблюдение |
|---|---:|---|
| Доступность | 3/4 | Есть фокус, закрытие диалога по Escape, управление с клавиатуры и режим сокращения движения. Проверка экранным диктором не проводилась. |
| Производительность | 3/4 | Нет сдвигов и неудачных запросов. Крупные планы салона и диска масштабируются на широком экране. |
| Оформление | 3/4 | Часть локальных оттенков и размеров шрифта отсутствует в перечне токенов. |
| Адаптивность | 4/4 | На 24 ширинах от 320 до 1920 px нет горизонтальной прокрутки и пересечений проверенных элементов управления. |
| Целостность | 4/4 | Проверены четыре ракурса, выбор работ, пороговые цены и обе ссылки с подготовленной заявкой. |
| **Итого** | **17/20** | **Хорошо** |

Оценка по критериям аудита Impeccable. Сводка замечаний по степени важности — P0 и P1 нет, одно P2 и одно P3.

- **P2.** В index.html, блок .scene, у исходных иллюстраций диска и салона ширина 507 и 505 px. При увеличении теряется резкость. Для публикации предпочтительны оригиналы большего разрешения.
- **P3.** В index.html есть локальные оттенки стекла и размеры для узких экранов. Детектор отметил 35 расхождений со шкалами DESIGN.md. При дальнейшем развитии стоит расширить набор токенов.

Статический детектор отметил две картинки без src и три скрытых изображения. Источники ракурсов «Салон» и «Диски» задаются из встроенной галереи при запуске. Только активный ракурс видим. В Chrome все четыре кадра открылись и имели ненулевую ширину. Ещё одно замечание касается заданного в ТЗ тёплого свечения.

## Проверенные сценарии

- На 390×844 и 1440×900 Impeccable first-viewport подтвердил полную видимость сцены и кнопки расчёта, а также её реакцию на нажатие.
- В Chrome на 375, 390 и 1440 px проверены переключатели, диалог, Escape, добавление из каждой точки, повторный выбор полировки, три класса, пустой заказ и оба сообщения. Полный заказ — от 46 700 ₽. Только чернение резины — 300 ₽ без «от». Внешних отправок не было.
- С исходным HTML сопоставлены прайс, три цитаты с авторами, адрес и контактные ссылки. Исходный прайс не задаёт надбавок за класс.
- Для демонстрации приняты 30 минут на мойку, 15 минут на чернение резины, по 6 часов на химчистку и полировку, 4 часа на керамику. Это примерные значения, которые требуют сверки со студией. Время считается суммой длительностей.
- «Детейлинг кузова» выбирает полировку, «Керамика & Полировка» выбирает обе позиции, «Премиум-мойка» добавляет «Пена + вода», «Химчистка салона» выбирает одноимённую работу. Подробности открываются до добавления.
- Ракурс спереди сгенерирован для шоурума, прочие кадры и галерея взяты из исходного HTML. Отдельных снимков студии в проекте нет. Чтобы подключить их, рядом с index.html размещают car1.jpg–car3.jpg и добавляют data-local контейнеру .gallery.
- Встроен Manrope с кириллицей и лицензией SIL OFL. Файл share.jpg предназначен для превью ссылки. Адрес опубликованного сайта пока неизвестен.

## Дизайн и движение

Студия в Казани, режим Persuade. Акцент на осмотре и расчёте. Спокойные переходы ракурсов за 380 мс и короткая анимация суммы за 320 мс. Пульсация заканчивается через 4,4 секунды. При сокращении движения изменения видны сразу. Рекомендации Jakub Krehel и Jhey Tompkins применены к сцене, Emil Kowalski — к частым действиям.

Визуальная проверка после исправлений — ship. Проверка производительности design-taste-frontend — 0 ошибок, 6 предупреждений в двух размерах окна. После прогона прописаны размеры всех ракурсов и устранена отложенная загрузка общих с галереей изображений. Предупреждения проверки текста касаются восклицательного знака в отзыве и исходных рейтингов. Они сохранены по ТЗ.

## Итоговая проверка design-taste-frontend

GATE: FAIL 50 (round 1 of 3)

Исключения для проверок не заданы. Базовый шаблон place ограничивает количество действий в первом экране, требует высоту секций в целое число экранов, шаблонную сетку, готовый модуль движения и анонимные контакты. Сохранены требуемые четыре точки, исходные телефон и маршрут, собственные переходы и высота секций по содержанию. На 390 px подпись химчистки расположена на 13 px выше края изображения внутри сцены, в пределах экрана. Полоса преимуществ продолжается ниже первого экрана. Проверка на переполнение окна и пересечение интерактивных элементов пройдена.

### Все открытые замечания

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
  FAIL container-edges  div#scene > img.view.active "Графитовое купе на подиуме, вид спереди"  [1440]
       "Графитовое купе на подиуме, вид " runs 596-1429px, outside the container lines of section 1 at 72-1368px: full width is for background layers and grounds only (SR-6)
  FAIL container-edges  div#scene > button.hot:nth-of-type(4) "Керамика & Полировка"  [1440]
       "Керамика & Полировка" runs 1153-1371px, outside the container lines of section 1 at 72-1368px: full width is for background layers and grounds only (and 1 more like it: "Керамика & Полировка") (SR-6)
  FAIL container-edges  div.viewer > div.controls > div.orbit > span "360° Интерактивный осмотр"  [1440]
       1 text block starts on a left line at x 770, 698px from the container's left: text starts on the container's left, or on one split line (x 622, 732, 842) (SR-6)
  FAIL container-edges  div.wrap > dl > div:nth-of-type(1) > dt "Пена + вода"  [1440]
       7 text blocks start on a left line at x 642, 570px from the container's left: text starts on the container's left, or on one split line (x 622, 732, 842) (also "Чернение резины", "Химчистка салона", "Полировка") (and 4 m
  FAIL row-lines        main#main > section.hero > aside.perks.wrap "Уютная комната ожидания Бесплатный кофе "  [1440]
       a row of 2 items: its last item ends at 632px, the container's right line at 1368px (2px either way) (SR-7)
  FAIL row-lines        div#scene > img.view.active "Графитовое купе на подиуме, вид спереди"  [1440]
       "Графитовое купе на подиуме, вид " ends at 1429px, past the container's right line at 1368px (SR-7)
  FAIL row-lines        div#scene > button.hot:nth-of-type(4) "Керамика & Полировка"  [1440]
       "Керамика & Полировка" ends at 1371px, past the container's right line at 1368px (SR-7)
  FAIL split-pair       main#main > section.hero > div.wrap.showroom "ШАНХАЙ • КАЗАНЬ ДЕТЕЙЛИНГ& АВТОМОЙКА От "  [1440]
       the two columns of the split start 74px apart at the top (centred on each other): a split's columns are top-aligned, 8px either way (SR-8)
  FAIL split-pair       section#calc > div.wrap > div.calc-layout "Класс автомобиля Седан Кроссовер Внедоро"  [1440]
       the split's columns are off the page's one pair of lines: its right column starts at x 933, the first split's at 603; its right column starts at x 933, on none of the split lines 732 (k=6) (SR-8)
  FAIL split-pair       section#price > div.wrap "Прайс-лист Пена + водаот 400 ₽ Чернение "  [1440]
       the split's columns are off the page's one pair of lines: its right column starts at x 642, the first split's at 603; its right column starts at x 642, on none of the split lines 732 (k=6) (and 1 more like it: "Как заеха
  FAIL spill            div#scene > button.hot:nth-of-type(2) "Химчистка салона"  [390]
       runs 13px past the top edge of the panel it sits on (div#scene > img.view.active)
  FAIL edge-left        section.hero div.viewer "Детейлинг кузова Химчистка салон"  [1440]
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
       ends at y 1033, past the fold (844): 1.22 screens tall
```
