Of course! Here is a detailed documentation of the provided CSS code.

# CSS Style Documentation

This document provides a detailed explanation of the CSS code for a modern, dark-themed, single-page website layout. The stylesheet is well-structured, using CSS variables for easy theme management, flexbox and grid for layout, and includes subtle animations and responsive design principles.

## 1. Root Variables

The `:root` selector is used to declare global CSS variables. This is a best practice for managing a consistent design system, as it allows you to change a value in one place and have it update across the entire site.

```css
:root {
    --primary-color: #6a11cb;
    --secondary-color: #2575fc;
    --dark-bg: #121212;
    --light-bg: #1e1e1e;
    --text-color: #e0e0e0;
    --text-muted: #a0a0a0;
    --font-family: 'Poppins', sans-serif;
}
```

-   `--primary-color` & `--secondary-color`: Define the main accent colors, used for gradients, links, and highlights.
-   `--dark-bg` & `--light-bg`: Define the two shades of dark backgrounds for the main body and alternating sections, creating visual depth.
-   `--text-color` & `--text-muted`: Define the primary text color and a lighter, secondary color for subtitles or less important text.
-   `--font-family`: Sets the global font for the website to 'Poppins'.

## 2. Global Styles

These are foundational styles applied to the entire document to ensure consistency.

```css
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: var(--font-family);
    background-color: var(--dark-bg);
    color: var(--text-color);
    line-height: 1.6;
}
```

-   **CSS Reset (`*`)**: The universal selector `*` is used to remove default browser margins and padding. `box-sizing: border-box` is a crucial rule that makes layout and sizing more intuitive by including padding and border in the element's total width and height.
-   **HTML**: `scroll-behavior: smooth;` enables a smooth scrolling animation when a user clicks on an anchor link (e.g., `<a href="#section">`).
-   **Body**: Sets the default font, background color, and text color for the entire page, pulling from the variables defined in `:root`.

## 3. Header & Navigation

This section styles the fixed header that remains at the top of the page.

```css
.main-header {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    z-index: 1000;
    background: rgba(18, 18, 18, 0.8);
    backdrop-filter: blur(10px);
    /* ... */
}
```

-   `.main-header`: Creates a "sticky" header that is fixed to the top of the viewport.
    -   `z-index: 1000;` ensures the header stays above other content.
    -   `background: rgba(18, 18, 18, 0.8);` provides a semi-transparent background.
    -   `backdrop-filter: blur(10px);` creates a "frosted glass" effect, blurring the content that scrolls behind the header.
-   `.navbar`: Uses `display: flex` to align its children (logo and nav links) horizontally. `justify-content: space-between` pushes the logo to the left and the links to the right.
-   `.logo`: Styles the site logo with a large font size and bold weight. The `.logo-alt` class is used to apply the primary color to a part of the logo for emphasis.
-   `.nav-links a`: Styles the navigation links.
    -   It has a `position: relative` to serve as an anchor for its pseudo-element.
    -   The `::after` pseudo-element creates an animated underline effect. It starts with `width: 0` and expands to `width: 100%` on hover, revealing a gradient line.

## 4. Buttons

This section defines reusable styles for call-to-action (CTA) buttons.

```css
.cta-button, .cta-button-small {
    /* ... */
    background: linear-gradient(90deg, var(--primary-color), var(--secondary-color));
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.cta-button:hover, .cta-button-small:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
}
```

-   A gradient background is applied using the primary and secondary colors.
-   The corners are rounded with `border-radius: 50px` to create a "pill" shape.
-   On hover, a `transform` lifts the button slightly (`translateY(-3px)`) and a `box-shadow` is added to give a sense of depth and interactivity.
-   `.cta-button-small` is a modifier class for a smaller version of the main button.

## 5. Hero Section

The "hero" is the large introductory section at the top of the page.

```css
.hero-section {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    /* ... */
}
```

-   `min-height: 100vh`: Makes the section take up at least the full height of the browser window.
-   `display: flex` is used along with `align-items` and `justify-content` to perfectly center the `.hero-content` vertically and horizontally.
-   A subtle background pattern is added using `url('...')`.
-   **Gradient Headline (`#hero-headline`)**: This is a key visual effect.
    -   `background: linear-gradient(...)`: The gradient is applied as a background to the text.
    -   `-webkit-background-clip: text`: Clips the background to the shape of the text.
    -   `-webkit-text-fill-color: transparent`: Makes the text color itself transparent, revealing the gradient background behind it.
-   **Typing Cursor Animation**: The `::after` pseudo-element on the headline adds an underscore `_`. The `typing-cursor` keyframe animation makes it blink by alternating its opacity between `1` and `0`.

## 6. General Section Styling

These classes provide a consistent structure for all content sections on the page.

```css
.content-section {
    padding: 6rem 5%;
    text-align: center;
    max-width: 1400px;
    margin: 0 auto;
}
```

-   `.content-section`: A wrapper for standard sections, providing consistent padding and centering the content horizontally with `margin: 0 auto`.
-   `.alt-bg`: A utility class to apply the alternate `--light-bg` color, used to create visual separation between sections.
-   `.section-title` & `.section-subtitle`: Provide consistent typography for section headings.

## 7. Features & Testimonials Sections

Both of these sections use a responsive grid to display cards of content.

```css
.features-grid, .testimonials-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 2rem;
}
```

-   **Responsive Grid**: The magic happens with `grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));`.
    -   This tells the grid to create as many columns as can fit (`auto-fit`).
    -   Each column will be a minimum of `280px` wide (`minmax(280px, ...)`).
    -   The `1fr` unit allows the columns to grow equally to fill any remaining space.
    -   This one line of code makes the grid automatically wrap items onto new rows on smaller screens without needing media queries.
-   `.feature-card`: Has a hover effect that lifts it up and adds a more prominent shadow, drawing attention to it.
-   `.testimonial-card`: Features a distinct `border-left` colored with the primary accent color, visually separating it from other card types.

## 8. Animations on Scroll

This system provides a simple way to fade in elements as they enter the viewport.

```css
.animate-on-scroll {
    opacity: 0;
    transform: translateY(30px);
    transition: opacity 0.6s ease-out, transform 0.6s ease-out;
}

.animate-on-scroll.is-visible {
    opacity: 1;
    transform: translateY(0);
}
```

-   **Initial State (`.animate-on-scroll`)**: Elements with this class start as invisible (`opacity: 0`) and slightly moved down (`transform: translateY(30px)`).
-   **Visible State (`.is-visible`)**: When an element scrolls into view, a JavaScript script (not included here) would add the `.is-visible` class. This triggers the transition, causing the element to fade in (`opacity: 1`) and slide up to its original position (`transform: translateY(0)`).

## 9. Responsive Design

The `@media` queries adjust the layout for smaller screens like tablets and mobile phones.

```css
@media (max-width: 992px) {
    .nav-links { display: none; } /* Simplified for demo */
    .how-it-works-container { flex-direction: column; }
    /* ... */
}

@media (max-width: 576px) {
    #hero-headline { font-size: 2.2rem; }
    /* ... */
}
```

-   **On screens up to 992px wide (Tablets):**
    -   The navigation links are hidden (in a real-world scenario, they would be replaced by a hamburger menu icon).
    -   The `how-it-works` section switches from a horizontal (`row`) to a vertical (`column`) layout.
-   **On screens up to 576px wide (Mobile):**
    -   Font sizes for major headings are reduced to prevent them from taking up too much space.
    -   The padding for content sections is reduced to provide more room for content.