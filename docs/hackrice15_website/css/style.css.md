Of course! Here is a detailed documentation of the provided CSS code in Markdown format.

# CSS Documentation: Futuristic Landing Page

This document provides a detailed explanation of the CSS code for a futuristic, tech-themed event or product landing page. The stylesheet uses a dark theme with neon accent colors, modern fonts, and various animations to create a dynamic and engaging user experience.

## Global Styles and Variables

### `:root` Color Palette

The entire color scheme of the website is controlled by CSS Custom Properties (variables) defined within the `:root` selector. This makes it easy to change the site's theme by modifying just these values.

```css
:root {
    --primary-color: #00e5ff;      /* A bright cyan, used for highlights, links, and CTAs */
    --secondary-color: #ff00c1;    /* A vibrant magenta, used for glitch effects and accents */
    --background-color: #0a0a1a;   /* A very dark blue, the main page background */
    --text-color: #e0e0e0;         /* A light grey for all standard body text */
    --card-bg: #1a1a3a;          /* A dark blue for card-like elements (timeline, sponsors) */
}
```

### Base and Reset Styles

These styles provide a consistent baseline across all browsers.

-   **Universal Reset (`*`)**: Removes default `margin` and `padding` from all elements. `box-sizing: border-box;` is set to ensure that padding and borders are included in the element's total width and height, simplifying layout calculations.
-   **`html`**: Enables smooth scrolling behavior when a user clicks on an anchor link (e.g., `<a href="#about">`).
-   **`body`**:
    -   Sets the primary font to `'Roboto Mono'`, a monospaced font that enhances the tech aesthetic.
    -   Applies the background and text colors defined in the `:root` variables.
    -   `overflow-x: hidden;` prevents horizontal scrolling.

## Animated Starry Background

A key visual feature of the page is the animated starry background that gives a sense of being in space.

-   **`#stars-container`**: A `fixed` position container that covers the entire viewport (`width: 100%`, `height: 100%`). It is placed behind all other content using `z-index: -1`.
-   **`.star`**: Represents an individual star. These are positioned `absolute`ly within the container (their `top` and `left` positions are likely set by JavaScript). They are given a `border-radius: 50%` to make them circular.
-   **`@keyframes twinkle`**: This animation creates a gentle twinkling effect for each star.
    -   At `0%` and `100%`, the star is invisible (`opacity: 0`) and scaled down (`transform: scale(0.5)`).
    -   At `50%`, the star is fully visible (`opacity: 1`) and at its normal size (`transform: scale(1)`).

```css
#stars-container {
    position: fixed;
    width: 100%;
    height: 100%;
    z-index: -1;
}

.star {
    position: absolute;
    background-color: white;
    border-radius: 50%;
    animation: twinkle linear infinite;
}

@keyframes twinkle {
    0%, 100% { opacity: 0; transform: scale(0.5); }
    50% { opacity: 1; transform: scale(1); }
}
```

## Header and Navigation

The header is a "glassmorphism" style bar that remains fixed at the top of the page.

-   **`header`**: A `fixed` element with a semi-transparent background (`rgba(10, 10, 26, 0.5)`). The `backdrop-filter: blur(10px)` creates a frosted glass effect over the content that scrolls behind it. `z-index: 100` ensures it stays on top.
-   **`nav`**: Uses `display: flex` with `justify-content: space-between` to position the logo on the left and the navigation links on the right.
-   **`.logo`**: Styled with the futuristic `'Orbitron'` font, a large font size, and a `text-shadow` using the primary color to give it a neon glow.
-   **`nav ul li a`**: Navigation links have a smooth `transition` on their color and text-shadow, changing to the primary color with a glow on `:hover`.

## Hero Section

This is the main "above-the-fold" content that users see first. It's designed to be impactful.

### Hero Layout and Title

-   **`#hero`**: A full-height section (`min-height: 100vh`) that uses flexbox to perfectly center its content.
-   **`.hero-content h1`**: The main headline, using the `'Orbitron'` font at a very large size.

### Glitch Text Effect

A complex and eye-catching animation is applied to the main headline to make it look like a malfunctioning digital display.

-   **`.glitch`**: This class is applied to the `h1` element. It uses `text-shadow` to create offset colored copies of the text. The `animation: glitch` property applies a rapid shaking effect.
-   **`.glitch:before`, `.glitch:after`**: Two pseudo-elements are layered on top of the original text. They both inherit the text from a `data-text` attribute (which should be set on the HTML element). They are then animated with different `clip-path` keyframes (`glitch-top`, `glitch-bottom`) to create the appearance of sliced, disjointed text blocks that flicker and move independently. This combination creates a convincing and chaotic glitch effect.

### Countdown and CTA

-   **`#countdown`**: A flex container that arranges the time blocks horizontally.
-   **`.time-block`**: Each block (Days, Hours, etc.) has a semi-transparent background, a neon border, and displays the time value in a large, glowing font.
-   **`.cta-button`**: The primary call-to-action button. It has a solid background using the primary color, a neon `box-shadow`, and a subtle `scale` and `shadow` animation on hover to make it feel more interactive.

## Page Sections and Components

### General Section Styling

-   **`section`**: Each major content section (`#about`, `#timeline`, etc.) has consistent padding and a faint border at the bottom to visually separate it from the next.
-   **`section h2`**: Section titles are centered and styled similarly to the logo, using the `'Orbitron'` font and primary color.

### Timeline

A vertical timeline to display a schedule or roadmap.

-   **`.timeline`**: The main container. A pseudo-element (`::after`) is used to create the central vertical line with a neon glow.
-   **`.timeline-item`**: Each event in the timeline. On desktop, they are positioned on alternating sides of the central line. An `::after` pseudo-element on each item creates the circular "node" on the central line.
-   **`.timeline-content`**: The box containing the details for each timeline event, styled with the `--card-bg` color.

### FAQ (Frequently Asked Questions)

An interactive accordion-style FAQ section.

-   **`.faq-item`**: A container for a single question and answer.
-   **`.faq-question`**: Styled as a `button` for accessibility and interactivity. A `+` sign is added using an `::after` pseudo-element. When the parent `.faq-item` has the class `.active`, this `+` rotates to become an `X`.
-   **`.faq-answer`**: The answer content. Its `max-height` is animated from `0` to a larger value to create a smooth expand/collapse effect. This is a common and effective technique for CSS-only accordions.

### Sponsors

-   **`.sponsor-grid`**: A responsive grid that automatically adjusts the number of columns based on screen width (`grid-template-columns: repeat(auto-fit, minmax(200px, 1fr))`).
-   **`.sponsor-logo`**: Each sponsor logo container has a card-like appearance and a hover effect that lifts it up (`transform: translateY(-10px)`) and intensifies its shadow.

## Animations and Responsive Design

### Scroll Animation

-   **`.scroll-animate`**: A utility class used for "reveal on scroll" animations. Elements with this class start as transparent (`opacity: 0`) and slightly moved down (`transform: translateY(30px)`).
-   **`.scroll-animate.visible`**: When this class is added (presumably by JavaScript when the element enters the viewport), the element smoothly fades in and slides up into its final position.

### Media Queries (Responsive Design)

The `@media (max-width: 768px)` block contains styles for mobile devices and tablets.
-   The main navigation menu (`nav ul`) is hidden (a mobile "hamburger" menu would typically be implemented with JavaScript).
-   Font sizes for the hero section are reduced to fit smaller screens.
-   The countdown timer blocks are stacked vertically (`flex-direction: column`).
-   The two-column timeline is converted into a **single-column layout** to work better in a narrow viewport. All items are moved to the right of the line, which is itself shifted to the left side of the screen.