document.addEventListener('DOMContentLoaded', () => {
    const chaosContainer = document.getElementById('chaos-container');
    const words = ['COFFEE', 'MORE', 'FASTER', 'AWAKE', 'FOCUS', 'WHY?', 'BUZZZZ'];

    function createChaos() {
        const chaosWord = document.createElement('div');
        chaosWord.classList.add('chaos-word');
        chaosWord.textContent = words[Math.floor(Math.random() * words.length)];
        
        chaosWord.style.top = `${Math.random() * 100}vh`;
        chaosWord.style.left = `${Math.random() * 100}vw`;
        
        const randomColor = `rgb(${Math.random() * 255}, ${Math.random() * 255}, ${Math.random() * 255})`;
        chaosWord.style.color = randomColor;

        chaosContainer.appendChild(chaosWord);

        setTimeout(() => {
            chaosWord.remove();
        }, 1900); // remove just before animation ends
    }

    setInterval(createChaos, 100); // Spawn a new word every 100ms
});