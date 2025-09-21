Of course! Here is a detailed documentation of the provided CSS code.

# CSS Documentation: Search Page Styles

This CSS code defines the visual styling for a web page that closely resembles the Google search homepage. It includes styles for the header, main search area, footer, and responsive adjustments for smaller screens.

The stylesheet is logically divided into several sections:
*   [General Styles](#general-styles)
*   [Header](#header)
*   [Main Content](#main-content)
*   [Footer](#footer)
*   [Responsive Design](#responsive-design)

---

## General Styles

This section sets up the foundational styles for the entire document, defining default typography, colors, and a basic layout structure.

```css
/* General Styles */
body {
    margin: 0;
    font-family: Arial, sans-serif;
    color: #202124;
    display: flex;
    flex-direction: column;
    min-height: 100vh;
}

a {
    text-decoration: none;
    color: inherit;
}

a:hover {
    text-decoration: underline;
}
```

*   **`body`**:
    *   `margin: 0;`: Removes the default browser margin.
    *   `font-family: Arial, sans-serif;`: Sets the default font for the entire page.
    *   `color: #202124;`: Defines a dark gray as the default text color.
    *   `display: flex; flex-direction: column;`: Establishes a vertical flex container.
    *   `min-height: 100vh;`: Ensures the body takes up at least the full height of the viewport. This is crucial for keeping the footer at the bottom of the page on pages with little content.

*   **`a` (Anchor/Link)**:
    *   `text-decoration: none;`: Removes the default underline from links.
    *   `color: inherit;`: Makes links inherit their color from their parent element.
    *   The `:hover` pseudo-class adds an underline when a user hovers their mouse over a link, providing visual feedback.

---

## Header

This section styles the header at the top of the page, which typically contains navigation links, an apps icon, and a sign-in button.

```css
/* Header */
header {
    padding: 15px 20px;
    display: flex;
    justify-content: flex-end;
    align-items: center;
}

header nav {
    display: flex;
    align-items: center;
    gap: 15px;
}
/* ... More styles ... */
```

*   **`header`**:
    *   Uses flexbox (`display: flex`) to arrange its children.
    *   `justify-content: flex-end;` aligns all items to the far right of the header.

*   **`header nav`**:
    *   This is a flex container for the navigation items themselves.
    *   `gap: 15px;` creates space between the navigation links, app icon, and button.

*   **`.nav-link`**: Styles the "Gmail" and "Images" links with a specific font size and color.

*   **`.app-icon-container`**:
    *   A circular container for the "apps" icon.
    *   A subtle `background-color` transition is applied on hover for a smooth visual effect.

*   **`.app-icon`**: Defines the size and `fill` color of the SVG icon within the container.

*   **`.sign-in-btn`**:
    *   Styles a prominent "Sign in" button with a blue background and white text.
    *   A `transition` is applied to the `box-shadow` property, creating a subtle lift effect when the user hovers over the button.

---

## Main Content

This section styles the central part of the page, including the logo, the search bar, and the search buttons.

```css
/* Main Content */
main {
    flex-grow: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding-bottom: 100px;
}
/* ... More styles ... */
```

*   **`main`**:
    *   `flex-grow: 1;`: Allows the main section to expand and fill any available vertical space between the header and footer.
    *   `display: flex; ...`: Uses flexbox to center all its content (logo, search bar, buttons) both vertically and horizontally.
    *   `padding-bottom: 100px;`: Adds space at the bottom to prevent content from being hidden behind the fixed footer.

*   **`.logo-container img`**: Sets a fixed width and height for the main logo image.

*   **`.search-bar-wrapper`**:
    *   This is the container for the search input field and its icons.
    *   It has rounded corners (`border-radius: 24px`) and a default border.
    *   **Interactive Effect**: The `:hover` and `:has(.search-input:focus)` selectors are used to apply a `box-shadow` and remove the border when the user either hovers over the search bar or focuses on the input field inside it. This provides a modern, interactive feel.

*   **`.search-icon`, `.mic-icon`**: Styles the search (magnifying glass) and microphone icons inside the search bar, setting their color and size.

*   **`.search-input`**: Styles the text input field itself to be transparent and borderless, seamlessly integrating it into the `.search-bar-wrapper`.

*   **`.button-container`**: A flex container that centers the search buttons and adds space between them using `gap`.

*   **`.search-btn`**:
    *   Styles the "Google Search" and "I'm Feeling Lucky" buttons.
    *   They have a light gray background and a subtle border change and shadow on hover.
    *   `user-select: none;` prevents the button text from being highlighted on click.

*   **`.language-offer`**: Styles the small text link that can appear below the buttons (e.g., "Google offered in: ...").

---

## Footer

This section styles the footer, which is fixed to the bottom of the viewport.

```css
/* Footer */
footer {
    background: #f2f2f2;
    font-size: 14px;
    color: #70757a;
    position: fixed;
    bottom: 0;
    width: 100%;
}
/* ... More styles ... */
```

*   **`footer`**:
    *   `position: fixed;`: This is the key property that makes the footer stick to the bottom of the browser window, even when the user scrolls.
    *   `bottom: 0; width: 100%;`: Positions the footer at the very bottom and makes it span the full width of the viewport.
    *   It has a light gray `background` and a muted text `color`.

*   **`.footer-location`**: Styles the top part of the footer, which displays the user's country and is separated by a bottom border.

*   **`.footer-links`**: A flex container that uses `justify-content: space-between` to push the left and right groups of links to opposite ends of the footer.

*   **`.footer-left`, `.footer-right`**: These are flex containers for the link groups, with `gap` used to create space between individual links.

---

## Responsive Design

This final section contains a media query to adjust the layout for small screens, such as mobile phones.

```css
/* Responsive Design */
@media (max-width: 600px) {
    .footer-links {
        flex-direction: column;
        gap: 15px;
    }
    .footer-left, .footer-right {
        justify-content: center;
        flex-wrap: wrap;
        gap: 15px 25px;
    }
}
```

*   **`@media (max-width: 600px)`**: These styles will only apply when the browser's viewport width is 600 pixels or less.
*   **`.footer-links`**: On small screens, the main footer link container switches to `flex-direction: column`, stacking the left and right link sections on top of each other.
*   **`.footer-left`, `.footer-right`**: The link groups themselves are centered and allowed to wrap onto multiple lines (`flex-wrap: wrap`) if they don't fit on a single line, improving readability on narrow screens.