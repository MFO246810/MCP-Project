Of course! Here is a detailed documentation for the provided CSS code, formatted in Markdown.

# CSS Style Guide Documentation

This document provides a detailed explanation of the CSS code, which establishes a modern, dark-themed base styling for a web project. It covers font imports, color variables, global resets, and foundational styles for layout, typography, and common components.

---

## 1. Font Import

The stylesheet begins by importing the 'Poppins' font from Google Fonts. This ensures the custom font is available for use throughout the website.

```css
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
```

*   **`@import`**: A CSS rule used to import styles from other stylesheets.
*   **Font Weights**: It specifically requests font weights `300` (light), `400` (regular), `600` (semi-bold), and `700` (bold).
*   **`display=swap`**: This parameter tells the browser to display text with a fallback font immediately while the custom font is loading, which improves perceived performance and prevents invisible text.

---

## 2. Root Variables

The `:root` pseudo-class is used to define global CSS custom properties (variables). This makes it easy to maintain a consistent color scheme and typography throughout the project. Changing a value here will update it everywhere it's used.

```css
:root {
  --primary-color: #0D1B2A;
  --secondary-color: #1B263B;
  --accent-color: #415A77;
  --light-color: #E0E1DD;
  --highlight-color: #778DA9;
  --shadow-color: rgba(0, 0, 0, 0.2);
  --font-family: 'Poppins', sans-serif;
}
```

### Color Palette & Font

*   `--primary-color`: `#0D1B2A` - A very dark blue, intended for the main background color.
*   `--secondary-color`: `#1B263B` - A slightly lighter dark blue, likely for secondary background elements like cards or panels.
*   `--accent-color`: `#415A77` - A muted slate blue, used for accents and less prominent elements.
*   `--light-color`: `#E0E1DD` - An off-white/light grey, used for the main text color to provide good contrast against the dark background.
*   `--highlight-color`: `#778DA9` - A brighter, desaturated blue. Used for interactive elements like links and decorative accents.
*   `--shadow-color`: `rgba(0, 0, 0, 0.2)` - A semi-transparent black, intended for use in `box-shadow` properties.
*   `--font-family`: `'Poppins', sans-serif` - Sets the primary font for the entire document to 'Poppins', with a generic `sans-serif` font as a fallback.

---

## 3. Global Resets & Base Styles

These rules establish a consistent baseline across all browsers and elements.

### Universal Box-Sizing and Reset

This is a common and highly recommended reset.

```css
*,
*::before,
*::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}
```

*   `*`, `*::before`, `*::after`: This selector targets every single element on the page, including their `::before` and `::after` pseudo-elements.
*   `box-sizing: border-box`: This changes the CSS box model. Now, an element's `width` and `height` properties will include its `padding` and `border`, but not the `margin`. This makes creating layouts much more intuitive.
*   `margin: 0; padding: 0;`: This removes the default margin and padding that browsers apply to many elements (like headings, paragraphs, and lists), preventing unexpected spacing issues.

### HTML and Body Styles

These rules define the foundational styles for the entire document.

```css
html {
  scroll-behavior: smooth;
}

body {
  font-family: var(--font-family);
  background-color: var(--primary-color);
  color: var(--light-color);
  line-height: 1.6;
}
```

*   **`html`**:
    *   `scroll-behavior: smooth;`: Enables smooth scrolling when a user clicks on an anchor link that navigates to another part of the same page (e.g., `<a href="#section2">`).
*   **`body`**:
    *   `font-family: var(--font-family);`: Applies the 'Poppins' font defined in the root variables.
    *   `background-color: var(--primary-color);`: Sets the global background color.
    *   `color: var(--light-color);`: Sets the global text color.
    *   `line-height: 1.6;`: Sets the line height to 1.6 times the font size, which improves readability for blocks of text.

---

## 4. Layout & Typography

These classes and element selectors style the basic layout and text elements.

### Container

The `.container` class is a utility for creating a centered, max-width content area. This is essential for keeping content from stretching to the full width of very large screens.

```css
.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
}
```

*   `max-width: 1200px;`: The content will not exceed 1200px in width.
*   `margin: 0 auto;`: Centers the container horizontally within its parent.
*   `padding: 0 2rem;`: Adds 2rem of padding on the left and right sides to prevent content from touching the edges of the viewport on smaller screens.

### Text Elements

These rules provide default styling for links, lists, and headings.

```css
a {
  color: var(--highlight-color);
  text-decoration: none;
  transition: color 0.3s ease;
}

a:hover {
  color: var(--light-color);
}

ul {
  list-style: none;
}

h1, h2, h3, h4 {
  font-weight: 600;
  line-height: 1.2;
}
```

*   **Links `<a>`**:
    *   `color: var(--highlight-color);`: Sets the default link color.
    *   `text-decoration: none;`: Removes the default underline from links.
    *   `transition: color 0.3s ease;`: Adds a smooth transition effect when the link's color changes, such as during a hover.
    *   `a:hover`: Changes the link color to the main light text color on mouse-over, providing clear visual feedback.
*   **Unordered Lists `<ul>`**:
    *   `list-style: none;`: Removes the default bullet points from lists.
*   **Headings `<h1>` - `<h4>`**:
    *   `font-weight: 600;`: Sets a semi-bold weight for major headings.
    *   `line-height: 1.2;`: Reduces the line height for headings to make them appear tighter and more distinct than paragraph text.

---

## 5. Components & Sections

These styles are for reusable components and major page sections.

### Section Title

The `.section-title` class provides a consistent, centered style for the main title of a section, complete with a decorative underline.

```css
.section-title {
  text-align: center;
  font-size: 2.5rem;
  margin-bottom: 3rem;
  color: var(--light-color);
  position: relative;
  padding-bottom: 1rem;
}

.section-title::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 80px;
  height: 4px;
  background-color: var(--highlight-color);
  border-radius: 2px;
}
```

*   **`.section-title` styles**:
    *   `text-align: center;`: Centers the title text.
    *   `font-size: 2.5rem;`: Makes the title large and prominent.
    *   `margin-bottom: 3rem;`: Adds significant space below the title.
    *   `position: relative;`: This is crucial for positioning the `::after` pseudo-element relative to the title itself.
    *   `padding-bottom: 1rem;`: Adds space between the title text and the decorative underline.
*   **`.section-title::after` styles**:
    *   This pseudo-element creates the small underline.
    *   `content: '';`: Required for any pseudo-element to be rendered.
    *   `position: absolute;`: Positions the line relative to the `.section-title`.
    *   `bottom: 0; left: 50%; transform: translateX(-50%);`: This combination is a classic technique to horizontally center an absolutely positioned element.
    *   `width`, `height`, `background-color`, `border-radius`: These properties style the line itself, giving it a specific size, color, and rounded corners.

### Section Padding

This rule applies consistent vertical padding to all `<section>` elements, ensuring uniform spacing between different content blocks on the page.

```css
section {
  padding: 6rem 0;
}
```

*   `padding: 6rem 0;`: Adds 6rem of padding to the top and bottom of each section, and 0 padding to the left and right (as the inner `.container` will handle horizontal spacing).