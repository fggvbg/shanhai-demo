---
name: "Шанхай · Казань"
description: "Осмотр автомобиля и расчёт услуг в тёмном шоуруме."
colors:
  bg: "#0B0C0E"
  ink: "#fafafa"
  muted: "#b7b7be"
  orange: "#FF6B1A"
  warm: "#ff853e"
  on-orange: "#1b0e05"
  focus: "#ffb677"
typography:
  display:
    fontFamily: "Manrope, Arial, sans-serif"
    fontSize: "min(5.22vw,79px)"
    fontWeight: 800
    lineHeight: 1.1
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
    textColor: "{colors.on-orange}"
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

# Design System: Шанхай · Казань

## Overview

**Creative North Star: "Тёмный автошоурум"**

В центре сцены стоит графитовое купе на подиуме. Янтарный свет связывает автомобиль с точками осмотра, выбранными работами и кнопкой расчёта.

Изображения встроены в HTML через data URI. Вид спереди создан с помощью ImageGen. Кузов, салон, диски и три иллюстрации галереи взяты из исходного index.html. Виды салона и дисков используют те же файлы, что и галерея.

**Key Characteristics:**
- Стеклянная навигация над сценой.
- Подписанные точки осмотра с круглым плюсом.
- Крупная сумма и кольцо с числом выбранных работ.

## Colors

### Primary

Янтарный (#FF6B1A) выделяет выбор, точки и дугу кольца. Тёплый оранжевый (#ff853e) отмечает цены в прайсе и иконки. На ярких кнопках текст тёмный (#1b0e05).

### Neutral

Графит (#0B0C0E) служит фоном. Основной текст почти белый (#fafafa), пояснения серые (#b7b7be).

## Typography

Manrope с запасным шрифтом Arial объединяет заголовки и расчёт. Заголовки набраны плотнее основного текста. В суммах и ценах используются равноширинные цифры.

### Hierarchy

- Главный заголовок до 79 px и заголовки разделов 32–58 px имеют вес 800. На телефоне главный заголовок занимает две строки при размере 10.85vw.
- Названия групп набраны кеглем 21 px с весом 750, основной текст 16 px с весом 500, обычные кнопки 15 px с весом 800.
- Итоговая сумма занимает одну строку. Размер меняется от 30 до 48 px, при ширине до 368 px уменьшается до 26 px.

## Layout

Контейнер занимает 90% ширины, максимум 1360 px. Текст и сцена делят первый экран в пропорции 41/59. До 1040 px меню сворачивается, до 900 px итог переходит под форму, до 840 px автомобиль занимает отдельную строку.

При ширине до 650 px боковые поля составляют 18 px. Услуги и галерея выстраиваются в одну колонку. Три класса автомобиля остаются в одном ряду.

## Elevation & Depth

Навигация размывает фон на 24 px, точки осмотра на 16 px, подложка диалога на 6 px. Тени отделяют навигацию (`0 12px 48px #0002`) и точки (`0 6px 20px #0004`) от изображения. Карточкам хватает полупрозрачной границы в 1 px.

## Shapes

Кнопки и переключатели имеют форму капсулы. Радиус карточек, фотографий и диалога равен 22 px, флажка услуги — 8 px. Класс автомобиля при ширине до 1160 px превращается в карточку, до 650 px её радиус уменьшается до 18 px.

## Components

- **Навигация и действия.** Ссылки при наведении становятся оранжевыми. Основная кнопка залита янтарным градиентом, дополнительная сохраняет полупрозрачный фон.
- **Осмотр.** Активный ракурс выделен заливкой. Точка открывает диалог с описанием, ценой и действием «Добавить в расчёт».
- **Выбор.** Радиокнопка задаёт один класс, флажки позволяют сочетать услуги. Выбранную работу отмечают галочка, рамка и цвет цены.
- **Итог.** Кольцо показывает долю выбранных услуг из пяти. При пустом выборе ссылки на отправку недоступны и показаны серым цветом.
- **Обратная связь.** При наведении кнопка поднимается на 2 px, при нажатии сжимается до 97,5%. Контур фокуса (#ffb677) имеет толщину 3 px и отступ 4 px. При клавиатурном управлении и включённом сокращении движения переходы отключаются.

## Do's and Don'ts

### Do:
- **Do** Сохраняйте область нажатия точки и переключателя ракурса высотой от 44 px.
- **Do** Показывайте «от» в итоге, если хотя бы одна цена задана нижней границей.

### Don't:
- **Don't** Выдавать иллюстрации за фотографии работ студии.
- **Don't** Обозначать примерное время как подтверждённое.
