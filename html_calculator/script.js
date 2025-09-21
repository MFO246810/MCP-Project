document.addEventListener('DOMContentLoaded', () => {
    const display = document.getElementById('display');
    const buttons = document.querySelector('.buttons');
    let currentInput = '';
    let shouldResetDisplay = false;

    buttons.addEventListener('click', (e) => {
        if (!e.target.matches('button')) return;

        const button = e.target;
        const value = button.dataset.value;
        
        handleInput(value);
    });

    function handleInput(value) {
        if (value === 'AC') {
            clearAll();
        } else if (value === 'DEL') {
            deleteLast();
        } else if (value === '=') {
            calculate();
        } else if (['+', '-', '*', '/', '%'].includes(value)) {
            handleOperator(value);
        } else {
            handleNumber(value);
        }
        updateDisplay();
    }

    function clearAll() {
        currentInput = '';
        display.textContent = '0';
    }

    function deleteLast() {
        if (currentInput.length > 1) {
            currentInput = currentInput.slice(0, -1);
        } else {
            currentInput = '';
        }
        if (currentInput === '') display.textContent = '0';
    }

    function calculate() {
        if (currentInput === '') return;
        try {
            let expression = currentInput.replace(/%/g, '/100*');
            const result = new Function('return ' + expression)();
            currentInput = String(result);
            shouldResetDisplay = true;
        } catch (error) {
            currentInput = 'Error';
            shouldResetDisplay = true;
        }
    }

    function handleOperator(value) {
        if (currentInput === '' && value !== '-') return;
        if (shouldResetDisplay) shouldResetDisplay = false;

        const lastChar = currentInput[currentInput.length - 1];
        if (['+', '-', '*', '/'].includes(lastChar)) {
            currentInput = currentInput.slice(0, -1) + value;
        } else {
            currentInput += value;
        }
    }

    function handleNumber(value) {
        if (shouldResetDisplay) {
            currentInput = '';
            shouldResetDisplay = false;
        }
        if (value === '.' && currentInput.includes('.')) return;
        currentInput += value;
    }
    
    function updateDisplay() {
        if (currentInput === '') {
            display.textContent = '0';
        } else {
            display.textContent = currentInput;
        }
        display.style.transform = 'scale(1.02)';
        setTimeout(() => display.style.transform = 'scale(1)', 100);
    }
});