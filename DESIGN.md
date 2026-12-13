---
name: "Шанхай · Казань"
description: "Осмотр автомобиля и расчёт услуг в тёмном шоуруме."
colors:
  bg: "#0C0918"
  ink: "#f8f7ff"
  muted: "#c7c0d8"
  accent: "#C084FC"
  warm: "#cfabff"
  on-accent: "#ffffff"
  focus: "#ebc4ff"
typography:
  display:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "min(5.15vw,78px)"
    fontWeight: 800
    lineHeight: 1.04
    letterSpacing: "-.04em"
  headline:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "clamp(32px,3.8vw,58px)"
    fontWeight: 800
    lineHeight: 1.12
    letterSpacing: "-.04em"
  title:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "21px"
    fontWeight: 750
    lineHeight: 1.5
    letterSpacing: "-.025em"
  body:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "16px"
    fontWeight: 500
    lineHeight: 1.5
  label:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "15px"
    fontWeight: 800
    lineHeight: 1.5
  sum:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "clamp(30px,3.1vw,48px)"
    fontWeight: 800
    lineHeight: 1.18
    letterSpacing: "-.035em"
rounded:
  check: "8px"
  card: "22px"
  pill: "999px"
spacing:
  controls: "10px"
  services: "12px"
  gallery: "20px"
  groups: "32px"
components:
  button-primary:
    textColor: "{colors.on-accent}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "13px 24px"
  button-secondary:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "13px 24px"
  navigation:
    rounded: "{rounded.pill}"
    padding: "11px 12px 11px 30px"
  view-tab:
    rounded: "{rounded.pill}"
    padding: "10px clamp(13px,1.45vw,22px)"
  hotspot:
    rounded: "{rounded.pill}"
    padding: "6px 16px 6px 8px"
  vehicle:
    rounded: "{rounded.pill}"
    padding: "8px"
  service:
    rounded: "{rounded.card}"
    padding: "15px 20px"
  estimate:
    rounded: "{rounded.card}"
    padding: "clamp(22px,2.4vw,38px)"
---

# Шанхай · Ночной Токио

В студии «Шанхай» владелец осматривает автомобиль, выбирает работы и получает предварительную стоимость. Ночной Токио с луной и отражениями служит фоном для серебристого Porsche. Светлый прайс и отзывы отделяют осмотр от записи.

## Материалы и цвет

Основа меняется от #0C0918 до #17112E. Оттенки #8B5CF6 и #C084FC подчёркивают края подиума и стеклянных карточек. На тёмном фоне используем сталь и лаванду, для выделения зоны — золото. Прайс и отзывы лежат на #F4F2FA, основной текст здесь #191428, цены и ссылки фиолетовые. В форме галочка и обводка дублируют цвет выбора.

## Типографика и сетка

Manrope встроен в HTML. Выразительный заголовок имеет вес 800 и две строки. Основной контент ограничен 1360 px. На узком экране поля составляют 18 px, сцена занимает почти всю ширину. От 840 px и ниже заголовок находится над машиной. При ширине до 650 px услуги и отзывы идут одной колонкой.

## Поведение

После открытия щётка стирает пену примерно за 2,6 секунды. Любое из действий «Пропустить», Escape, Tab и прокрутка открывает страницу. На точном указателе курсор принимает форму катаны и оставляет короткий световой след. При сокращении движения или паузе след и автоматическое движение отключаются.

Один ракурс Porsche движется вместе со светом, сеткой и подиумом. Горизонтальный жест меняет перспективу, вертикальный оставлен прокрутке. Выбор зоны приближает соответствующую часть автомобиля, касание сцены возвращает общий план. Мойка связана с «Пена + вода», кузов с полировкой, покрытие с керамикой и полировкой. Кнопка дисков подсвечивает колесо без добавления услуг. Клавиши Home и Escape возвращают общий план.

## Происхождение изображений

Porsche и ночная панорама созданы для v5 в ImageGen, это художественная сцена. Галерея содержит три встроенные иллюстрации услуг из предыдущей версии. Их нельзя выдавать за фотографии клиентских работ. Цены, цитаты, рейтинги, ссылки и контакты взяты из исходной страницы. Длительности работ остаются приблизительными.
