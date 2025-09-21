Of course! Here is a detailed documentation for the provided JavaScript code.

# Calculator Script Documentation

## Overview

This JavaScript code implements the logic for a standard web-based calculator. It listens for user clicks on calculator buttons, processes the input, performs calculations, and updates the display accordingly.

The script is wrapped in a `DOMContentLoaded` event listener, ensuring that it only runs after the entire HTML document has been loaded and parsed.

```javascript
document.addEventListener('DOMContentLoaded', () => {
    // ... all calculator logic ...
});
```

---

## Core Concepts & State Management

The calculator's state is managed by a few key variables:

*   **`display`**: A constant holding the reference to the calculator's screen element (e.g., a `<div>` or `<p>` with the ID `display`).
*   **`buttons`**: A constant holding a reference to the container element that holds all the calculator buttons.
*   **`currentInput`**: A string that stores the sequence of numbers and operators the user has entered. This string is built up and evaluated.
*   **`shouldResetDisplay`**: A boolean flag that determines if the display should be cleared before the next number is entered. This is set to `true` after a calculation (`=`) is performed, so a new calculation can be started without manually clearing the previous result.

## Event Handling

A single event listener is attached to the parent `buttons` container to efficiently manage all button clicks. This technique is known as **event delegation**.

```javascript
buttons.addEventListener('click', (e) => {
    // 1. Check if the clicked element is a button
    if (!e.target.matches('button')) return;

    // 2. Get the button's value from its data-value attribute
    const button = e.target;
    const value = button.dataset.value;
    
    // 3. Process the input
    handleInput(value);
});
```

*   When a click occurs anywhere inside the `.buttons` element, the code first checks if the clicked target was actually a `<button>`. If not, it does nothing.
*   If a button was clicked, it retrieves the value stored in the button's `data-value` attribute (e.g., `<button data-value="+">+</button>`).
*   This value is then passed to the main `handleInput` function to be processed.

---

## Function Breakdown

### `handleInput(value)`

This function acts as a central router. Based on the `value` of the button pressed, it calls the appropriate specialized function. After the logic is handled, it calls `updateDisplay()` to show the result on the screen.

*   If `value` is `'AC'`, it calls `clearAll()`.
*   If `value` is `'DEL'`, it calls `deleteLast()`.
*   If `value` is `'='`, it calls `calculate()`.
*   If `value` is an operator (`+`, `-`, `*`, `/`, `%`), it calls `handleOperator()`.
*   Otherwise, it assumes the `value` is a number or a decimal point and calls `handleNumber()`.

### `clearAll()`

This is the "All Clear" (AC) function. It resets the calculator to its initial state.
*   It clears the `currentInput` string.
*   It sets the `display` text content back to '0'.

### `deleteLast()`

This function implements the "Delete" (DEL) or backspace functionality.
*   It removes the last character from the `currentInput` string using `slice(0, -1)`.
*   If the `currentInput` becomes empty after deletion, it ensures the display shows '0'.

### `handleNumber(value)`

This function appends a number or a decimal point to the `currentInput`.
*   If `shouldResetDisplay` is `true` (meaning a previous calculation just finished), it first clears `currentInput` before appending the new number.
*   It includes a check to prevent multiple decimal points from being added.

### `handleOperator(value)`

This function appends a mathematical operator to the `currentInput`.
*   It prevents an operator (except for a leading negative sign) from being the very first character.
*   If the last character entered was also an operator, it replaces the old operator with the new one. This prevents invalid expressions like `5*+3`.
*   Otherwise, it simply appends the operator to the `currentInput` string.

### `calculate()`

This function performs the mathematical evaluation of the `currentInput` string.

```javascript
function calculate() {
    if (currentInput === '') return;
    try {
        // 1. Handle percentage operator
        let expression = currentInput.replace(/%/g, '/100*');
        // 2. Evaluate the expression safely
        const result = new Function('return ' + expression)();
        // 3. Update state with the result
        currentInput = String(result);
        shouldResetDisplay = true;
    } catch (error) {
        // 4. Handle errors
        currentInput = 'Error';
        shouldResetDisplay = true;
    }
}
```

1.  **Percentage Handling**: It first replaces any instance of the `%` operator with its mathematical equivalent, `/100*`, to ensure correct calculation (e.g., `10%5` becomes `10/100*5`).
2.  **Evaluation**: It evaluates the expression string using `new Function('return ' + expression)()`. This is a safer alternative to `eval()` that creates a new, anonymous function from the string and immediately executes it. It is sandboxed within its own function scope, which offers some protection against unintended side effects.
3.  **State Update**: The `currentInput` is replaced with the calculated `result`, and the `shouldResetDisplay` flag is set to `true`.
4.  **Error Handling**: The entire process is wrapped in a `try...catch` block. If the expression is malformed (e.g., `5+*3`), the `new Function()` will throw an error. The `catch` block will then set the display to "Error".

### `updateDisplay()`

This function is responsible for updating the calculator's screen and providing visual feedback.
*   It sets the `display` element's `textContent` to the value of `currentInput`. If `currentInput` is empty, it displays '0'.
*   It adds a subtle "pop" animation by slightly increasing the display's scale and then returning it to normal after 100 milliseconds, giving the user visual confirmation of their input.