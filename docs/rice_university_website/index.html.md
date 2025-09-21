Of course. Here is a detailed documentation of the provided HTML code.

# Website Documentation: Rice University Promotional Page

This document provides a detailed explanation of the HTML, CSS, and JavaScript code for a modern, single-page promotional website for Rice University.

## 1. Overview

This code creates a visually appealing and interactive landing page for Rice University. It is a self-contained HTML file, meaning all the styling (CSS) and interactivity (JavaScript) are included within the same file.

Key features of the page include:
*   **Sticky, Translucent Header:** A navigation bar that stays at the top of the screen as the user scrolls, with a subtle blur effect. It also hides automatically when scrolling down and reappears when scrolling up.
*   **Full-Screen Hero Section:** An immersive, full-viewport introductory section with a background image, an overlay, and a prominent title.
*   **Animated Content Sections:** As the user scrolls, content sections fade and slide into view for a dynamic experience.
*   **Responsive Grid Layouts:** The page uses modern CSS Grid to organize content into columns, which automatically adjust for different screen sizes.
*   **Consistent Branding:** CSS variables are used to maintain a consistent color and typography scheme that aligns with Rice University's branding.

---

## 2. HTML Structure

The HTML document is structured semantically using tags like `<header>`, `<main>`, and `<footer>` to organize the content logically.

```html
<body>
    <header class="main-header" id="main-header">
        <!-- Navigation Bar -->
    </header>

    <section class="hero">
        <!-- Full-screen welcome area -->
    </section>

    <main>
        <section id="about" class="content-section">
            <!-- About the University -->
        </section>

        <section id="academics" class="content-section">
            <!-- Academic Schools -->
        </section>

        <section id="campus-life" class="content-section">
            <!-- Residential College System -->
        </section>
    </main>

    <footer class="main-footer">
        <!-- Footer content and social links -->
    </footer>
    
    <!-- Script includes -->
</body>
```

### Key Sections:

*   **`<header class="main-header">`**: This contains the main navigation bar.
    *   It has a `<nav>` element with a logo (`<a class="logo">`) and an unordered list (`<ul class="nav-links">`) of links that jump to different sections of the page (e.g., `#about`).
*   **`<section class="hero">`**: This is the first thing a visitor sees. It takes up the full height of the browser window (`100vh`) and displays the university's name and motto.
*   **`<main>`**: This element acts as a container for the primary content of the page, which is split into three `content-section` articles.
    *   **`#about`**: An introduction to the university's history, laid out in a two-column grid.
    *   **`#academics`**: A section listing the various schools, using a two-column grid that reverses its order on mobile devices.
    *   **`#campus-life`**: A feature on the residential college system, using a responsive grid of "cards" to display the college names.
*   **`<footer class="main-footer">`**: The footer at the bottom of the page, containing address information, copyright, and social media links.
*   **`<script>` tags**:
    *   The first script tag loads the **Font Awesome** library, which is used to display the social media icons in the footer.
    *   The second script tag contains the custom JavaScript for the page's animations.

---

## 3. CSS Styling

The CSS is embedded within a `<style>` block in the `<head>` of the document. It handles all visual aspects of the page, from layout and color to animations and responsiveness.

### Global Styles & Variables

*   **Font Importing**: The page imports the 'Merriweather' (serif) and 'Montserrat' (sans-serif) fonts from Google Fonts.
*   **CSS Custom Properties (Variables)**: At the top of the CSS, variables are defined within the `:root` selector. This allows for easy management of the site's color scheme.

    ```css
    :root {
        --rice-blue: #00205B;
        --rice-gray: #505050;
        --light-gray: #f4f4f4;
        --accent-color: #C1B59E;
        --text-color: #333;
    }
    ```
*   **General Resets**: The `*` selector applies a basic reset to remove default browser margins and paddings. The `body` selector sets the default fonts and colors for the entire page.

### Component Styling

*   **Header & Navigation (`.main-header`, `.navbar`)**
    *   The header is made sticky with `position: fixed`.
    *   `backdrop-filter: blur(10px)` creates the "frosted glass" effect, blurring the content that scrolls behind it.
    *   The navigation links (`.nav-links a`) have a sleek hover effect where an underline grows from the center, created using the `::after` pseudo-element and CSS transitions.

*   **Hero Section (`.hero`)**
    *   A full-screen background is achieved with `height: 100vh`.
    *   The background uses a `linear-gradient` overlay on top of an image. This darkens the image, making the white text on top more readable.
    *   `display: flex` is used to perfectly center the `hero-content` both vertically and horizontally.

*   **Content Sections & Animations (`.content-section`)**
    *   The sections are initially styled to be invisible (`opacity: 0`) and slightly moved down (`transform: translateY(30px)`).
    *   When a section becomes visible on the screen (handled by JavaScript), the `.is-visible` class is added. This class changes the `opacity` to `1` and `transform` to `translateY(0)`, triggering a smooth fade-in and slide-up animation.
    *   `content-section:nth-child(even)` gives every other section a light gray background color for visual separation.

*   **Layout Grids (`.grid-2`, `.colleges-grid`)**
    *   The `.grid-2` class creates a simple two-column layout using `display: grid`.
    *   The `.colleges-grid` uses a powerful CSS Grid feature for responsiveness:
        ```css
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        ```
        This tells the browser to create as many columns as can fit, with each column being a minimum of `280px` wide. On smaller screens, columns that don't fit will automatically wrap to the next line.

*   **Responsive Design (`@media`)**
    *   A media query `(@media(max-width: 768px))` contains styles that apply only on screens 768px wide or smaller.
    *   Inside this block:
        *   The navigation bar stacks vertically.
        *   The two-column grids (`.grid-2`) collapse into a single column.
        *   The `.reverse-mobile` class demonstrates how `order` can be used to visually re-arrange grid items on mobile without changing the HTML structure.

---

## 4. JavaScript Interactivity

The custom JavaScript code is placed at the bottom of the `<body>` inside a `<script>` tag. It is wrapped in a `DOMContentLoaded` event listener, which ensures the script only runs after the entire HTML document has been loaded and parsed.

### Scroll-Triggered Animations

This feature uses the **`IntersectionObserver` API**, which is a modern and highly efficient way to detect when an element enters the browser's viewport.

```javascript
const sections = document.querySelectorAll('.content-section');
const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
        }
    });
}, { threshold: 0.1 });

sections.forEach(section => {
    observer.observe(section);
});
```

*   **How it works:**
    1.  It selects all elements with the class `.content-section`.
    2.  It creates an `observer` that will fire a callback function whenever a watched element becomes at least 10% visible (`threshold: 0.1`).
    3.  When an element becomes visible, the callback adds the `.is-visible` class to it, which triggers the CSS animation.
    4.  `observer.unobserve(entry.target)` tells the observer to stop watching the element after it has become visible, which is a good practice for performance.

### Auto-Hiding Header

This functionality provides a better user experience by giving more screen space to the content as the user scrolls down.

```javascript
let lastScrollTop = 0;
const header = document.getElementById('main-header');
window.addEventListener('scroll', function() {
    let scrollTop = window.pageYOffset || document.documentElement.scrollTop;
    if (scrollTop > lastScrollTop && scrollTop > 80) {
        // Scrolling Down
        header.style.top = '-80px';
    } else {
        // Scrolling Up
        header.style.top = '0';
    }
    lastScrollTop = scrollTop <= 0 ? 0 : scrollTop;
}, false);
```

*   **How it works:**
    1.  It attaches an event listener to the `window` that fires every time the user scrolls.
    2.  It compares the current scroll position (`scrollTop`) with the last known scroll position (`lastScrollTop`).
    3.  If the user is scrolling **down** (`scrollTop > lastScrollTop`), it hides the header by moving it up and out of the viewport (`top: -80px`).
    4.  If the user is scrolling **up**, it brings the header back into view (`top: '0'`).
    5.  Finally, it updates `lastScrollTop` to the current position for the next scroll event.