Of course! Here is a detailed documentation of the provided CSS code in Markdown format.

# Header Stylesheet Documentation

This CSS file defines the styles for the main header of a website. It includes styling for a fixed header that changes its appearance on scroll, a logo, a navigation menu with hover effects, and a cart icon.

The styles are designed to be modern and interactive, using CSS transitions for smooth animations and CSS Variables for easy theming.

---

## `.main-header`

This is the primary container for the header. It is designed to be a "sticky" header that remains fixed at the top of the page as the user scrolls.

```css
.main-header {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  padding: 1rem 0;
  z-index: 1000;
  transition: all 0.3s ease;
}
```

*   `position: fixed;`: This fixes the header's position relative to the viewport. It will stay at the top of the screen even when the user scrolls down the page.
*   `top: 0; left: 0;`: Positions the header at the very top-left corner of the viewport.
*   `width: 100%;`: Ensures the header spans the full width of the screen.
*   `padding: 1rem 0;`: Applies vertical padding to give the header content some space from the top and bottom edges.
*   `z-index: 1000;`: Sets a high stack order, ensuring the header appears on top of other content on the page.
*   `transition: all 0.3s ease;`: This is a key property for interactivity. It ensures that any changes to the header's properties (like `background-color` or `padding`) will be animated smoothly over 0.3 seconds. This is used for the "scrolled" state.

## `.main-header.scrolled`

This class is intended to be added to the `.main-header` element (likely via JavaScript) when the user has scrolled down the page. It modifies the header's appearance to make it more compact and visually distinct from its initial state.

```css
.main-header.scrolled {
  background-color: rgba(254, 249, 243, 0.9);
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
  padding: 0.5rem 0;
}
```

*   `background-color: rgba(254, 249, 243, 0.9);`: Adds a semi-transparent, light-colored background. This helps the header stand out against the content scrolling beneath it.
*   `box-shadow: 0 2px 10px rgba(0,0,0,0.1);`: Adds a subtle shadow below the header, creating a sense of depth and separating it from the page content.
*   `padding: 0.5rem 0;`: Reduces the vertical padding, making the header shorter and more compact.

## `.header-container`

This is a flexbox container inside the header that organizes its direct children (logo, navigation, cart icon).

```css
.header-container {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
```

*   `display: flex;`: Establishes a flexbox layout context.
*   `justify-content: space-between;`: Distributes the items along the main axis (horizontally). It places the first item at the start, the last item at the end, and distributes the remaining space evenly between the other items. This effectively pushes the logo to the left and the other items to the right.
*   `align-items: center;`: Aligns all items to the vertical center of the container.

## Logo (`.logo`)

These rules style the website logo.

```css
.logo {
  font-family: var(--heading-font);
  font-size: 1.8rem;
  color: var(--primary-color);
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.logo svg {
  color: var(--secondary-color);
}
```

*   The `.logo` class sets the font family, size, and color, using CSS Variables (`var(...)`) for easy theme management.
*   `display: flex;` and `align-items: center;` are used to vertically align the logo text with an associated SVG icon.
*   `gap: 0.5rem;` adds a small space between the logo text and the SVG icon.
*   The `.logo svg` rule specifically targets an SVG icon within the logo, allowing it to have a different color.

## Navigation (`.main-header nav` and `nav a`)

This section styles the main navigation menu and its links, including an animated underline effect on hover.

```css
.main-header nav {
  display: flex;
  gap: 2rem;
}

.main-header nav a {
  font-weight: 700;
  font-size: 1rem;
  padding: 0.5rem 0;
  position: relative;
  color: var(--primary-color);
}

.main-header nav a::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 0;
  width: 0;
  height: 3px;
  background-color: var(--secondary-color);
  transition: width 0.3s ease;
}

.main-header nav a:hover::after, .main-header nav a.active::after {
  width: 100%;
}
```

*   `.main-header nav`: Uses `display: flex` and `gap` to lay out the navigation links horizontally with `2rem` of space between them.
*   `.main-header nav a`: Styles the individual links with a bold font weight and sets `position: relative` so that the `::after` pseudo-element can be positioned relative to it.
*   `.main-header nav a::after`: This creates a pseudo-element that acts as an underline.
    *   It is positioned absolutely at the `bottom` of the link.
    *   It starts with a `width: 0`, making it invisible initially.
    *   `transition: width 0.3s ease;` ensures that when the width changes, it does so with a smooth animation.
*   `.main-header nav a:hover::after, .main-header nav a.active::after`: This rule targets the pseudo-element when the user hovers over the link (`:hover`) or when the link has an `.active` class (indicating the current page). It sets the `width` to `100%`, triggering the transition and making the underline appear to "grow" in from the left.

## Cart Icon (`.cart-icon`)

This styles a cart icon, giving it a subtle scaling effect on hover.

```css
.cart-icon {
  font-size: 1.5rem;
  color: var(--primary-color);
  cursor: pointer;
  transition: transform 0.2s ease;
}

.cart-icon:hover {
  transform: scale(1.1);
  color: var(--accent-color);
}
```

*   `.cart-icon`: Sets the initial font size (which often controls icon size), color, and adds a `pointer` cursor to indicate it's clickable. The `transition` ensures the `transform` property animates smoothly.
*   `.cart-icon:hover`: When a user hovers over the icon, it scales up by 10% (`transform: scale(1.1)`) and changes color, providing clear visual feedback.