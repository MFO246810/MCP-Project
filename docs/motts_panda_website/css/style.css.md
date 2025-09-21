Of course! Here is a detailed documentation for the provided CSS code, formatted in Markdown.

# CSS Style Documentation

This document provides a detailed explanation of the CSS code, which styles a modern, dark-themed, single-page website. The design is responsive and includes animations for a dynamic user experience.

## Table of Contents

1.  [Color Palette and Variables](#color-palette-and-variables-root)
2.  [Global Styles](#global-styles)
3.  [Layout and Section Styling](#layout-and-section-styling)
4.  [Component Styles](#component-styles)
    *   [Hero Section](#hero-section)
    *   [Intro Section](#intro-section)
    *   [Dual Focus Section & Cards](#dual-focus-section--cards)
    *   [Connection Section](#connection-section)
    *   [Conclusion Section](#conclusion-section)
    *   [Footer](#footer)
5.  [Animations](#animations)
6.  [Responsive Design](#responsive-design)

---

## Color Palette and Variables (`:root`)

CSS Custom Properties (variables) are defined in the `:root` selector to ensure a consistent color scheme throughout the website. This makes it easy to update the site's colors in one place.

```css
:root {
    --panda-red: #d1242c;
    --motts-blue: #004b8d;
    --dark-bg: #1a1a1a;
    --light-text: #f0f0f0;
    --card-bg: #2b2b2b;
    --accent-gold: #ffc72c;
}
```

*   `--panda-red`: A bright red, likely for branding or highlights.
*   `--motts-blue`: A deep blue, also likely for branding or highlights.
*   `--dark-bg`: A very dark gray, used as the primary background color for the page.
*   `--light-text`: An off-white color, used for primary text to ensure readability against the dark background.
*   `--card-bg`: A medium-dark gray, used for card and section backgrounds to create visual separation.
*   `--accent-gold`: A vibrant gold color, used for accents, titles, and borders.

## Global Styles

These styles apply to all elements or the main `body` tag, establishing a baseline for the entire page.

```css
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Montserrat', sans-serif;
    background-color: var(--dark-bg);
    color: var(--light-text);
    line-height: 1.6;
}
```

*   **Universal Selector (`*`)**: This is a CSS reset.
    *   `margin: 0;` and `padding: 0;` remove default browser spacing from all elements.
    *   `box-sizing: border-box;` changes the CSS box model so that an element's `width` and `height` properties include `padding` and `border`, which simplifies layout calculations.
*   **Body Styles**:
    *   `font-family`: Sets the default font to 'Montserrat'.
    *   `background-color`: Applies the dark background color defined in the variables.
    *   `color`: Sets the default text color to the light text variable.
    *   `line-height`: Provides a comfortable line spacing for better readability.

## Layout and Section Styling

A generic style is applied to all `<section>` elements to maintain consistent spacing.

```css
section {
    padding: 5rem 10%;
}
```

*   This rule adds significant vertical (`5rem`) and horizontal (`10%`) padding inside each major section of the page, creating whitespace and centering the content within a comfortable reading width.

## Component Styles

This section details the styling for the specific components and sections of the page.

### Hero Section

The `.hero-section` is a full-screen introductory area with a large background image and animated text.

```css
.hero-section {
    height: 100vh;
    background: linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.7)), url('...') no-repeat center center/cover;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    position: relative;
    color: white;
}

.hero-content .main-title {
    font-family: 'Playfair Display', serif;
    font-size: 5rem;
    text-shadow: 2px 2px 8px rgba(0,0,0,0.8);
    animation: fadeInDown 1.5s ease-out;
}

.hero-content .subtitle {
    font-size: 1.5rem;
    margin-top: 1rem;
    animation: fadeInUp 1.5s ease-out 0.5s;
    animation-fill-mode: backwards;
}
```

*   **`.hero-section`**:
    *   `height: 100vh`: Makes the section take up the full height of the user's viewport.
    *   `background`: Applies a background image with a semi-transparent black `linear-gradient` overlay. This darkens the image to make the text on top more legible. The image is centered and scaled to cover the entire area (`center center/cover`).
    *   `display: flex`, `align-items`, `justify-content`: Uses Flexbox to perfectly center its child content both vertically and horizontally.
*   **`.main-title` & `.subtitle`**:
    *   These rules style the text within the hero section.
    *   The `font-family` is changed to 'Playfair Display' for a more elegant, serif look on the main title.
    *   `text-shadow` is applied to the main title to make it pop against the background image.
    *   Each element has an `animation` applied (`fadeInDown` for the title, `fadeInUp` for the subtitle) to create a dynamic entrance effect when the page loads. The subtitle animation has a slight delay.

### Intro Section

A simple section to introduce content.

```css
.intro-section {
    background-color: var(--card-bg);
    text-align: center;
}

.intro-section h2 {
    font-family: 'Playfair Display', serif;
    font-size: 2.5rem;
    margin-bottom: 1rem;
    color: var(--accent-gold);
}
```

*   This section has a different background color (`--card-bg`) to distinguish it from the main page background.
*   The `h2` heading uses the 'Playfair Display' font and the `--accent-gold` color for emphasis.

### Dual Focus Section & Cards

This section displays two primary points of focus side-by-side in "card" elements.

```css
.dual-focus-section {
    display: flex;
    gap: 2rem;
    justify-content: center;
    flex-wrap: wrap;
}

.focus-card {
    flex: 1;
    min-width: 300px;
    max-width: 500px;
    border-radius: 10px;
    overflow: hidden;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.focus-card:hover {
    transform: translateY(-10px);
    box-shadow: 0 10px 20px rgba(0,0,0,0.5);
}

.motts-card h3 { color: var(--motts-blue); }
.panda-card h3 { color: var(--panda-red); }
```

*   **`.dual-focus-section`**: Uses Flexbox (`display: flex`) to arrange its children (the cards) in a row. `gap` adds space between them, and `flex-wrap: wrap` allows them to stack on smaller screens.
*   **`.focus-card`**:
    *   `flex: 1`: Allows the cards to grow and shrink equally to fill the available space.
    *   `min-width` and `max-width` control the card size and responsiveness.
    *   `transition`: Defines a smooth animation for the `transform` and `box-shadow` properties.
*   **`.focus-card:hover`**: Creates an interactive effect where hovering over a card lifts it slightly (`transform: translateY(-10px)`) and adds a pronounced shadow, giving it a sense of depth.
*   **`.motts-card` & `.panda-card`**: These modifier classes are used to apply specific branding colors (`--motts-blue` and `--panda-red`) to the headings within each card.

### Connection Section

This section uses a grid layout to display multiple "connection points".

```css
.connection-section {
    background-color: var(--card-bg);
}

.board {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
}

.connection-point {
    border: 2px dashed var(--accent-gold);
    padding: 1.5rem;
    border-radius: 5px;
    background-color: var(--dark-bg);
}
```

*   **`.board`**:
    *   `display: grid`: Establishes a grid container.
    *   `grid-template-columns: repeat(auto-fit, minmax(250px, 1fr))`: This is a powerful, responsive grid definition. It creates as many columns as will fit (`auto-fit`), where each column is at least `250px` wide and can grow to an equal fraction (`1fr`) of the available space. The grid automatically reflows as the screen size changes.
*   **`.connection-point`**: Styles the individual items within the grid with a dashed gold border and a dark background.

### Conclusion Section

A final, centered text section.

```css
.conclusion-section {
    text-align: center;
}

.conclusion-section h2 {
    font-family: 'Playfair Display', serif;
    font-size: 2.5rem;
    color: var(--accent-gold);
}
```

*   Similar to the intro section, this provides a space for concluding remarks with a large, gold-colored heading.

### Footer

The standard footer at the bottom of the page.

```css
footer {
    text-align: center;
    padding: 2rem;
    background-color: var(--card-bg);
    font-size: 0.9rem;
    color: #aaa;
}
```

*   The footer is centered, has its own background color, and uses a smaller, dimmer text color for secondary information like copyright notices.

## Animations

The stylesheet includes keyframe animations for page load effects and classes for scroll-triggered animations.

```css
/* Animations */
@keyframes fadeInDown { from { opacity: 0; transform: translateY(-50px); } to { opacity: 1; transform: translateY(0); } }
@keyframes fadeInUp { from { opacity: 0; transform: translateY(50px); } to { opacity: 1; transform: translateY(0); } }

.reveal-on-scroll {
    opacity: 0;
    transform: translateY(50px);
    transition: opacity 0.8s ease-out, transform 0.8s ease-out;
}

.reveal-on-scroll.visible {
    opacity: 1;
    transform: translateY(0);
}
```

*   **`@keyframes`**:
    *   `fadeInDown`: Defines an animation where an element fades in while moving down from an initial position of `-50px`.
    *   `fadeInUp`: Defines an animation where an element fades in while moving up from an initial position of `+50px`.
*   **Scroll-Reveal Effect**:
    *   `.reveal-on-scroll`: This class sets the *initial state* for elements that should be animated as they scroll into view. They are initially invisible (`opacity: 0`) and moved down (`transform: translateY(50px)`). A smooth `transition` is set.
    *   `.reveal-on-scroll.visible`: This class defines the *final state*. When `.visible` is added to an element (typically via JavaScript when the element enters the viewport), the element transitions to be fully visible (`opacity: 1`) and in its original position (`transform: translateY(0)`).

## Responsive Design

The `@media` query adjusts the layout and typography for screens with a maximum width of 768px (like tablets and mobile devices).

```css
@media (max-width: 768px) {
    .hero-content .main-title { font-size: 3rem; }
    .hero-content .subtitle { font-size: 1.2rem; }
    section { padding: 3rem 5%; }
    .dual-focus-section { flex-direction: column; align-items: center; }
}
```

*   Font sizes in the hero section are reduced to better fit smaller screens.
*   The padding on all `<section>` elements is reduced.
*   The `.dual-focus-section` layout is changed from a row (`flex-direction: row` is the default) to a single column (`flex-direction: column`), stacking the focus cards vertically.