Of course! Here is a detailed documentation of the provided CSS code in Markdown format.

---

# CSS Documentation: Modern Landing Page

This CSS code defines the styles for a modern, elegant, and responsive single-page website. It establishes a consistent theme using custom properties (variables), imports custom fonts for typography, and includes animations and responsive adjustments for a polished user experience.

The theme seems to be inspired by natural and organic products, suggested by the color palette (deep green, vibrant orange, off-white) and font choices.

## General Setup and Base Styles

This section covers the foundational styles for the entire document, including font imports, color variables, a CSS reset, and default styles for the body, containers, headings, and links.

```css
/* General Body Styles */
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Roboto:wght@300;400;500&display=swap');

:root {
  --primary-color: #006400; /* Deep Green */
  --secondary-color: #FFA500; /* Vibrant Orange */
  --text-color: #333333;
  --background-color: #FFF8F0; /* Off-white, like egusi */
  --footer-bg: #2C2C2C;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  font-family: 'Roboto', sans-serif;
  line-height: 1.6;
  background-color: var(--background-color);
  color: var(--text-color);
  overflow-x: hidden;
}

.container {
  max-width: 1200px;
  margin: auto;
  padding: 0 2rem;
}

h1, h2, h3 {
  font-family: 'Playfair Display', serif;
  color: var(--primary-color);
}

a {
  text-decoration: none;
  color: var(--primary-color);
  transition: color 0.3s ease;
}

a:hover {
  color: var(--secondary-color);
}
```

### Key Features:

*   **Font Import:** The stylesheet imports two fonts from Google Fonts:
    *   `Playfair Display`: A serif font used for headings, giving them an elegant and classic look.
    *   `Roboto`: A sans-serif font used for the main body text, chosen for its readability.
*   **CSS Variables (`:root`):** A color palette is defined using CSS custom properties. This makes it easy to maintain a consistent color scheme and update it from one central place.
*   **CSS Reset:** The universal selector (`*`) removes default margins and paddings and sets `box-sizing: border-box`. This ensures that padding and borders are included in an element's total width and height, simplifying layout calculations.
*   **Smooth Scrolling:** `scroll-behavior: smooth;` on the `<html>` element enables a smooth scrolling animation when a user clicks on an internal link (e.g., `<a href="#about">`).
*   **Body Defaults:** Sets the base font, line height, background color, and text color for the entire page. `overflow-x: hidden;` prevents horizontal scrolling.
*   **`.container` Class:** A reusable utility class that centers content and constrains its maximum width to `1200px`, ensuring the layout looks good on large screens.

## Header and Navigation

These styles create a sticky navigation bar that remains at the top of the viewport as the user scrolls.

```css
/* Header and Navigation */
.main-header {
  background: #ffffff;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
  position: fixed;
  width: 100%;
  top: 0;
  left: 0;
  z-index: 1000;
}

.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 0;
}

/* ... other navbar styles ... */
```

### Key Features:

*   **Sticky Header:** `.main-header` uses `position: fixed` to lock the header to the top of the screen. The `z-index: 1000` ensures it stays above other content.
*   **Flexbox Layout:** The `.navbar` uses `display: flex` and `justify-content: space-between` to position the logo on the left and the navigation links on the right.
*   **Logo Styling:** The logo uses the elegant `Playfair Display` font. A `<span>` element is used to apply the secondary color to a part of the logo text.
*   **Link Hover Effect:** Navigation links have a subtle transition effect. On hover, the text color changes and a border appears at the bottom, providing clear visual feedback to the user.

## Hero Section

This is the large, full-screen "welcome" area at the top of the page.

```css
/* Hero Section */
.hero {
  height: 100vh;
  background: linear-gradient(rgba(0, 100, 0, 0.7), rgba(0, 0, 0, 0.5)), url(...) center center/cover no-repeat;
  display: flex;
  justify-content: center;
  align-items: center;
  text-align: center;
  color: #fff;
  padding: 0 1rem;
}
/* ... */
.btn {
  display: inline-block;
  background: var(--secondary-color);
  color: #fff;
  padding: 1rem 2rem;
  border-radius: 50px;
  /* ... */
}
```

### Key Features:

*   **Full Viewport Height:** `height: 100vh;` makes the hero section take up the entire height of the browser window.
*   **Background Overlay:** A `linear-gradient` is applied on top of the background image. This darkens the image, increasing the contrast and making the white text on top more readable.
*   **Centered Content:** Flexbox (`display: flex`, `justify-content`, `align-items`) is used to perfectly center the `.hero-content` both vertically and horizontally.
*   **Call-to-Action Button (`.btn`):** A reusable button style is defined with a rounded shape and a hover effect that lifts it slightly (`transform: translateY(-3px)`), making it feel interactive.

## Content Sections

This section defines a general structure for all content sections (About, Products, Contact) and includes a scroll-triggered animation.

```css
/* Section Styles */
.section {
  padding: 6rem 0;
  opacity: 0;
  transform: translateY(30px);
  transition: opacity 0.8s ease, transform 0.8s ease;
}

.section.visible {
    opacity: 1;
    transform: translateY(0);
}
```

### Key Features:

*   **Consistent Padding:** The `.section` class applies uniform vertical padding to space out the content areas.
*   **Scroll Animation:** By default, sections are invisible (`opacity: 0`) and slightly shifted down. When the `.visible` class is added (presumably via JavaScript as the user scrolls), the section fades in and slides up into place. This creates a dynamic and engaging scrolling experience.
*   **Section Titles:** The `.section-title` and `.section-subtitle` classes provide a consistent hierarchy for headings within each section.

## Specific Section Breakdown

### About Section (`#about`)

A two-column layout that introduces the company or product.

*   **Layout:** Uses Flexbox to create a side-by-side layout with an image on one side (`.about-image`) and text on the other (`.about-text`).
*   **Image Styling:** The image is set as a `background` of a `div`, allowing for precise control over size and position using `background-size: cover`.

### Products Section (`#products`)

A responsive grid that showcases different products.

```css
.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}
```

*   **CSS Grid Layout:** The `.product-grid` uses `display: grid` for a powerful and flexible layout. The `repeat(auto-fit, minmax(300px, 1fr))` command is key for responsiveness: it creates as many columns as can fit, with each column being at least `300px` wide and expanding to share available space.
*   **Product Cards:** Each `.product-card` has a hover effect that lifts the card and adds a more prominent shadow, drawing the user's attention.

### Contact Section (`#contact`)

A clean and user-friendly contact form.

*   **Form Styling:** Styles are defined for form groups, labels, and input fields (`.form-control`).
*   **Focus State:** The `:focus` pseudo-class adds a colored border and a subtle glow to an input field when it is active, improving accessibility and user experience.

## Footer

The footer at the bottom of the page contains final links and copyright information.

*   **Layout:** The footer uses a dark background (`--footer-bg`) for contrast with the main page. Its contents (logo, social media links, copyright) are centered using Flexbox.
*   **Social Links:** Icons for social media are styled with a hover effect that changes their color to the site's secondary color.

## Animations and Responsive Design

### Keyframe Animation

```css
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}
```

*   A simple `fadeIn` animation is defined to make elements fade in and slide up. This is used on the `.hero-content` to create an impactful entrance effect when the page first loads.

### Responsive Adjustments

```css
@media(max-width: 768px) {
  /* ... responsive styles ... */
}
```

*   A media query targets screens with a maximum width of `768px` (tablets and mobile devices).
*   **Key Changes for Small Screens:**
    *   The navigation bar stacks vertically.
    *   Font sizes in the hero section are reduced to fit smaller screens.
    *   The two-column layout in the "About" section becomes a single-column, vertical layout.