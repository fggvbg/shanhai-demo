# «Шанхай» · проверка v4

GATE: OPEN 47 (rounds used up)

## Приёмка

Сборка проверена в настольном Chrome, включая эмуляцию мобильных экранов и касаний. На физических телефонах и в Safari проверка не проводилась. Обнаруженные проблемы с преждевременным закрытием интро на мобильном, первым Tab и видимостью дальних точек исправлены. Внешние сообщения не отправлялись.

| Проверка | Результат |
|---|---|
| Интро | На 375, 390 и 1440 px время до удаления слоя составило 1606, 1601 и 1603 мс соответственно. Проверены «Пропустить», Escape, Tab, прокрутка, изменение настройки движения и отказ canvas. |
| Поворот | На 720 положениях через 0,5° проверены соседство кадров, сумма непрозрачностей и непрерывность координат точек. В том числе на переходе от 315° к 0°. В покое отображается один ракурс. |
| Жесты | На 375 и 390 px горизонтальный жест переключил ракурс с инерцией, вертикальный прокрутил страницу. На 1440 px проверены мышь и прерывание. Проверены стрелки, Home и приостановка частиц. |
| Адаптивность | 48 комбинаций восьми углов с ширинами 320, 375, 390, 768, 1024 и 1440 px без наложений кнопок и горизонтальной прокрутки. Отдельно проверены 24 ширины от 320 до 1920 px. |
| Данные | Содержимое от начала калькулятора до конца main совпало с v3. Сверены 5 цен, 3 отзыва, адрес, ссылки и 11 изображений. Итог всех позиций от 46 700 ₽. Чернение резины отдельно 300 ₽. Время оценочное. |
| Заявки | Проверены 3 класса, отсутствие дублей, пустой заказ и тексты для обоих мессенджеров с классом, списком работ и суммой. |
| Ревью | Независимый рецензент перепроверил в Chrome первый Tab, смену видимости и пресеты 0°, 135°, 90°, 270°. На последних двух открываются крупные планы. Terra проверила снимки. У замечания Qwen о пересечении верхних точек не было пересечения по горизонтали. На 375 px между ними 55 px, на 390 px — 62 px. |

## Impeccable

Проверка first-viewport подтвердила 100% видимость сцены, видимость и отклик кнопки расчёта при 390×844 и 1440×900. Дополнительная проверка в Chrome прошла на 375×812 и 390×812. В detect остались семь предупреждений buried-raster о скрытых ракурсах. Каждый из восьми встроенных WebP проверен при активации. Цветная тень кнопки заменена нейтральной.

Motion-capture выдал 43 сигнала в обычном режиме и 0 при сокращении движения. Из них 41 на конце выборки и 2 в начале. Инструмент снял 160 мс и не управляет временем JavaScript. Доворот 45° → 135° занимает около 366 мс. Дополнительно снята траектория requestAnimationFrame в реальном времени. В установившемся режиме на 375 и 390 px шаг между соседними отсчётами составлял до 3°, максимальный наклон 1,59°, после остановки 0°. На тестовом компьютере в отдельном прогоне без записи снимков частота вызовов составляла около 165 Гц. Это измерение частоты вызовов, не гарантия частоты отрисовки на телефонах.

Ограничения движения сохраняются. В середине кроссфейда видны два силуэта, особенно если удерживать жест между позициями. При очень раннем довороте после немедленного пропуска интро в только что запущенном headless Chrome наблюдалась разовая задержка. При повторном замере после загрузки на всех трёх ширинах переход завершился плавно.

Экспертная оценка по критериям аудита составляет 17 из 20. Доступность, производительность и оформление получили по 3 из 4, адаптивность и целостность по 4 из 4. Экранный диктор не проверялся.

## Оформление и автоматические правила

Локальная студия, категория place. Manrope, графит #0E1015, медный свет #FF6B1A и #FFB067. Светильники и отражения выделяют подиум и расчёт. Пена открывает сцену, интерактивный осмотр ведёт к выбору работ. Все восемь ракурсов взяты из v3. Происхождение изображений описано в DESIGN.md.

За три прогона число замечаний design-taste-frontend уменьшилось с 49 до 47. Исключения для чекера не добавлялись. Требования сохранить реальные контакты, иллюстрации с подписями, четыре зоны, эффекты и калькулятор имеют приоритет над шаблоном place. На широком экране изображение и частицы выходят за границу колонки в свободное поле, оставаясь внутри окна. На мобильном преимущества продолжаются ниже первого экрана. Размеры секций зависят от содержимого.

### Открытые замечания автоматической проверки

Ниже приведены идентификаторы и наблюдения из последнего прогона.

```text
  FAIL spill            div#scene > div.plate > img.view.active "img: Porsche 911, спереди, нос влево"  [1440]
       runs 61px past the right edge of the panel it sits on (main#main > section.hero > div.wrap.showroom > div.viewer)
  FAIL spill            div#scene > canvas.mist  [1440]
       runs 61px past the right edge of the panel it sits on (main#main > section.hero > div.wrap.showroom > div.viewer) (and 1 more like it: svg.wires)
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
       the hero does not enter on load: no data-enter on the hero and no head line setting html.m-enter (motion.md, The hero's entrance)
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
       the two columns of the split start 60px apart at the top (centred on each other): a split's columns are top-aligned, 8px either way (SR-8)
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
