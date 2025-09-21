Of course! Here is a detailed documentation for the provided CSS code.

# CSS Documentation: Modern Calculator UI

This document provides a detailed explanation of the CSS code used to style a modern, dark-themed calculator interface. The styling focuses on creating a clean layout, responsive interactions, and a visually appealing design using flexbox, grid, and subtle animations.

---

## 1. Page Body Styling (`body`)

This section styles the entire page, setting up the background and centering the calculator component both vertically and horizontally.

```css
body {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
    background: linear-gradient(to right, #6a11cb, #2575fc);
    font-family: 'Arial', sans-serif;
    margin: 0;
}
```

### Key Properties:
*   `display: flex;`: Enables the Flexbox layout model for the `<body>` element.
*   `justify-content: center;`: Centers the child element (the calculator) horizontally on the main axis.
*   `align-items: center;`: Centers the child element vertically on the cross axis.
*   `height: 100vh;`: Sets the body's height to 100% of the viewport height, ensuring the vertical centering works across the full screen.
*   `background: linear-gradient(...)`: Applies a smooth color transition from a purple (`#6a11cb`) to a blue (`#2575fc`) as the page background.
*   `font-family: 'Arial', sans-serif;`: Sets the default font for the entire page.
*   `margin: 0;`: Removes the default margin from the body, preventing any unwanted spacing around the edges of the page.

---

## 2. Calculator Container (`.calculator`)

This class styles the main container that holds the display and all the buttons. It gives the calculator its distinct shape and appearance.

```css
.calculator {
    background-color: #22252D;
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    width: 320px;
}
```

### Key Properties:
*   `background-color: #22252D;`: Sets a dark, charcoal-like background color for the calculator body.
*   `padding: 20px;`: Adds 20 pixels of space inside the container, between the border and its contents (the display and buttons).
*   `border-radius: 20px;`: Rounds the corners of the calculator, giving it a modern, soft look.
*   `box-shadow: ...;`: Adds a subtle shadow effect beneath the calculator, making it appear to "lift" off the page.
*   `width: 320px;`: Defines a fixed width for the calculator.

---

## 3. Calculator Display (`.display`)

This styles the "screen" of the calculator where input and results are shown.

```css
.display {
    width: 100%;
    height: 80px;
    background-color: #292D36;
    color: #fff;
    text-align: right;
    padding: 20px;
    box-sizing: border-box;
    font-size: 2.5em;
    border-radius: 10px;
    margin-bottom: 20px;
    overflow: hidden;
    white-space: nowrap;
}
```
### Key Properties:
*   `width: 100%;`: Makes the display span the full width of its parent container (`.calculator`).
*   `background-color: #292D36;`: Sets a slightly lighter dark background for the display to distinguish it from the calculator body.
*   `color: #fff;`: Sets the text color to white for high contrast.
*   `text-align: right;`: Aligns the numbers to the right, which is standard for calculators.
*   `padding: 20px;`: Adds internal spacing.
*   `box-sizing: border-box;`: Ensures that the `padding` is included within the element's total `width` and `height`, preventing layout issues.
*   `font-size: 2.5em;`: Makes the text large and easily readable.
*   `border-radius: 10px;`: Applies slightly rounded corners to the display.
*   `margin-bottom: 20px;`: Adds space between the display and the button grid below it.
*   `overflow: hidden;` & `white-space: nowrap;`: These two properties work together to prevent text from wrapping to a new line and hide any content that overflows the display's width. This is useful for long numbers.

---

## 4. Button Layout and Styling

These rules define the layout for the button grid, the appearance of individual buttons, and their interactive states (hover, active).

### Button Grid (`.buttons`)

This class uses CSS Grid to arrange the calculator buttons into a neat, 4-column layout.

```css
.buttons {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 15px;
}
```
*   `display: grid;`: Enables the CSS Grid layout model.
*   `grid-template-columns: repeat(4, 1fr);`: Creates a grid with 4 equally sized columns. `1fr` is a fractional unit that tells each column to take up an equal share of the available space.
*   `gap: 15px;`: Sets the size of the space (the "gutter") between each grid item (button).

### General Button Style (`.btn`)

This is the base style applied to all buttons in the calculator.

```css
.btn {
    background-color: #272B33;
    color: #fff;
    border: none;
    border-radius: 15px;
    font-size: 1.5em;
    padding: 20px;
    cursor: pointer;
    transition: all 0.2s ease-in-out;
    box-shadow: 0 5px 10px rgba(0, 0, 0, 0.2);
}
```
*   `cursor: pointer;`: Changes the mouse cursor to a pointer (hand) on hover to indicate the element is clickable.
*   `transition: all 0.2s ease-in-out;`: Creates a smooth animation for any property changes (like background color on hover) over 0.2 seconds.
*   `box-shadow: ...;`: Adds a subtle shadow to each button to give it depth.

### Button Interactivity

These selectors and the keyframe animation provide visual feedback to the user when they interact with the buttons.

```css
.btn:hover {
    background-color: #3b404a;
}

.btn:active {
    transform: translateY(2px);
    box-shadow: 0 2px 5px rgba(0, 0, 0, 0.2);
    animation: button-press 0.1s linear;
}

@keyframes button-press {
    from {
        transform: scale(1);
    }
    to {
        transform: scale(0.95);
    }
}
```
*   `.btn:hover`: Darkens the button's background when the user hovers their mouse over it.
*   `.btn:active`: Applies styles when the button is being clicked.
    *   `transform: translateY(2px);`: Moves the button down by 2 pixels, simulating a physical press.
    *   `box-shadow: ...;`: Reduces the shadow to enhance the "pressed" effect.
    *   `animation: button-press ...;`: Triggers a custom animation named `button-press`.
*   `@keyframes button-press`: Defines the animation. It smoothly scales the button down to 95% of its original size and back, creating a quick press-and-release visual effect.

---

## 5. Specialized Button Styles

These modifier classes override the base `.btn` styles for specific buttons, such as operators, the equals sign, and the zero key.

```css
.operator {
    color: #34E795;
}

.equals {
    grid-column: span 2;
    background-color: #208D6E;
    color: #fff;
}

.equals:hover {
    background-color: #29b38a;
}

.zero {
    grid-column: span 2;
}
```

*   `.operator`: This class is intended for operator buttons (+, -, *, /). It changes their text color to a bright green (`#34E795`) to make them stand out.
*   `.equals`: This class styles the equals button.
    *   `grid-column: span 2;`: Makes the button take up the space of two columns in the grid.
    *   `background-color: #208D6E;`: Gives it a distinct green background color.
*   `.equals:hover`: Provides a unique hover effect for the equals button by slightly lightening its background color.
*   `.zero`: This class is for the "0" button.
    *   `grid-column: span 2;`: Makes the zero button wider by spanning it across two grid columns, which is a common layout in modern calculators.