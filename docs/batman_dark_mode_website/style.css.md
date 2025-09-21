Of course! Here is a detailed documentation for the provided CSS code.

# CSS Documentation: Modern Themed Webpage

This CSS file styles a modern, responsive webpage with a distinct futuristic or tech-inspired aesthetic. Its most notable features are the use of CSS Custom Properties to implement a seamless dark/light theme switcher, smooth transitions, and engaging animations.

## Core Concepts

*   **CSS Custom Properties (Variables):** The stylesheet heavily relies on variables defined in the `:root` pseudo-class. This allows for easy management of the color scheme and makes theme switching efficient.
*   **Dark/Light Theming:** Two complete color palettes (`--dark-*` and `--light-*`) are defined. A `.light-mode` class on the `<body>` element toggles which set of variables is applied to the page elements.
*   **Responsive Design:** A `@media` query is used to adjust the layout for smaller screens (e.g., mobile devices), ensuring a good user experience across different devices.
*   **Modern Fonts:** The design uses 'Roboto' for general text and 'Orbitron' for headers and the logo, giving it a clean, technical feel.
*   **Transitions & Animations:** Subtle transitions (`transition`) and animations (`@keyframes`) are used to provide smooth feedback for user interactions, such as hovering over elements or switching themes.

---

## `:root` - Theme Variables

This block defines the color palettes for the entire site using CSS Custom Properties. This is the central control panel for the site's theming.

```css
:root {
    /* Dark Mode Palette */
    --dark-bg: #0a0a0a;
    --dark-surface: #1a1a1a;
    --dark-text: #e0e0e0;
    --dark-accent: #ffd700; /* A gold-like color */
    --dark-quote: #ccc;

    /* Light Mode Palette */
    --light-bg: #f0f2f5;
    --light-surface: #ffffff;
    --light-text: #1c1e21;
    --light-accent: #003366; /* A dark blue color */
    --light-quote: #555;
}
```

*   **Dark Mode Variables:** Define colors for the default dark theme, featuring a black background (`--dark-bg`), off-black surfaces (`--dark-surface`), light grey text (`--dark-text`), and a striking gold accent (`--dark-accent`).
*   **Light Mode Variables:** Define colors for the light theme, using a light grey background (`--light-bg`), white surfaces (`--light-surface`), dark text (`--light-text`), and a professional dark blue accent (`--light-accent`).

---

## `body` and Theme Toggling

This section sets the default styles for the `<body>` element and defines how the theme is switched.

```css
body {
    margin: 0;
    font-family: 'Roboto', sans-serif;
    background-color: var(--dark-bg);
    color: var(--dark-text);
    transition: background-color 0.3s ease, color 0.3s ease;
}

body.light-mode {
    background-color: var(--light-bg);
    color: var(--light-text);
}
```

*   By default, the `body` uses the dark theme variables.
*   A `transition` is applied to `background-color` and `color` to ensure a smooth fade between themes over 0.3 seconds.
*   When the `<body>` element has the class `.light-mode`, its background and text colors are overridden with the light theme variables.

---

## `.navbar` - Navigation Bar

The navbar is styled to be fixed at the top of the viewport with a modern "glassmorphism" effect.

```css
.navbar {
    position: fixed;
    top: 0;
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 2rem;
    background-color: rgba(10, 10, 10, 0.8);
    backdrop-filter: blur(10px);
    z-index: 1000;
    transition: background-color 0.3s ease;
}

body.light-mode .navbar {
    background-color: rgba(255, 255, 255, 0.8);
}
```

*   `position: fixed` and `top: 0` keep the navbar visible at the top of the screen during scrolling.
*   `display: flex` with `justify-content: space-between` places its children (the logo and the theme switch) at opposite ends.
*   `background-color` is a semi-transparent black, and `backdrop-filter: blur(10px)` blurs the content scrolling behind it, creating the frosted glass effect.
*   In light mode, the background color switches to a semi-transparent white.

---

## Theme Switch Component

This section styles a custom checkbox to look like a toggle switch. It's a common and accessible pattern for UI toggles.

```css
/* Summary of the theme switch styles */
.theme-switch-wrapper { /* ... */ }
.theme-switch { /* ... */ }
.theme-switch input { /* Hidden checkbox */ }
.slider { /* The track of the switch */ }
.slider:before { /* The handle of the switch */ }

input:checked + .slider { /* Style when switch is ON (light mode) */ }
input:checked + .slider:before {
    transform: translateX(26px);
}
```

*   **HTML Structure:** The switch is made of a `<label class="theme-switch">`, an `<input type="checkbox">`, and a `<span class="slider">`.
*   **The Trick:** The actual checkbox (`input`) is hidden. The visual part of the switch is the `<span>` with the class `.slider`. The `<label>` ensures that clicking on the visual slider toggles the hidden checkbox.
*   **Visuals:**
    *   `.slider` is the grey background/track of the switch.
    *   `.slider:before` is the circular white handle.
*   **Interaction:**
    *   When the hidden `input` is `:checked` (toggled on), the adjacent slider (`+ .slider`) changes its background color to the accent color.
    *   The handle (`.slider:before`) moves to the right using `transform: translateX(26px)`.

---

## Page Sections

### `.hero-section`

This is the large banner section at the top of the page, designed to make a strong visual impact.

```css
.hero-section {
    height: 60vh;
    background-image: url('https://source.unsplash.com/1600x900/?gotham,city,night');
    background-size: cover;
    background-position: center;
    display: flex;
    /* ... */
    margin-top: 60px; /* Navbar height */
}

.hero-overlay {
    background-color: rgba(0, 0, 0, 0.6);
    padding: 2rem;
    border-radius: 10px;
}
```

*   It occupies 60% of the viewport height (`60vh`).
*   It has a dynamic background image fetched from Unsplash.
*   `margin-top` is set to push the section down below the fixed navbar.
*   A semi-transparent black overlay (`.hero-overlay`) is placed over the background image to improve the readability of the text on top of it.

### `.content-section` and `.card-container`

These classes structure the main content of the page into distinct sections and cards.

```css
.content-section {
    background-color: var(--dark-surface);
    border-left: 5px solid var(--dark-accent);
    /* ... */
    animation: fadeIn 0.6s forwards;
}

.content-section:hover {
    transform: translateY(-5px);
}

.card-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1.5rem;
}

.card:hover {
    transform: scale(1.05);
    box-shadow: 0 0 15px var(--dark-accent);
}
```

*   **`.content-section`**:
    *   Acts as a container for a block of content.
    *   Features a colored `border-left` that serves as an accent.
    *   Has a `fadeIn` animation, making it appear by sliding up and fading in when the page loads.
    *   Lifts slightly on hover (`transform: translateY(-5px)`) for a subtle interactive feel.
*   **`.card-container`**:
    *   Uses `display: grid` to create a flexible, responsive grid of cards.
    *   `repeat(auto-fit, minmax(250px, 1fr))` tells the browser to fit as many columns as possible, with each column being at least `250px` wide. The columns will grow equally to fill any remaining space.
*   **`.card`**:
    *   Individual items within the grid.
    *   They scale up slightly (`transform: scale(1.05)`) and gain a glow effect (`box-shadow`) on hover, matching the current theme's accent color.

---

## Responsive Design

This media query adjusts the layout for screens with a maximum width of `768px` (like tablets and mobile phones).

```css
@media (max-width: 768px) {
    .hero-section h1 {
        font-size: 2rem;
    }
    .navbar {
        padding: 1rem;
        flex-direction: column;
        height: auto;
    }
    .hero-section { margin-top: 100px; }
}
```

*   The main heading in the hero section is made smaller to fit better on narrow screens.
*   The navbar's items are stacked vertically (`flex-direction: column`) instead of horizontally.
*   The top margin of the hero section is increased to account for the now-taller navbar.