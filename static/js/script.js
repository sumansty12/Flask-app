document.addEventListener('DOMContentLoaded', () => {
    // Update time dynamically
    const timeDisplay = document.getElementById('time-display');
    
    function updateTime() {
        const now = new Date();
        timeDisplay.textContent = now.toLocaleTimeString('en-US', { 
            hour12: false, 
            hour: '2-digit', 
            minute: '2-digit', 
            second: '2-digit' 
        });
    }
    
    setInterval(updateTime, 1000);
    updateTime();

    // Button interaction
    const btn = document.getElementById('action-btn');
    btn.addEventListener('click', () => {
        btn.textContent = 'Awesome!';
        btn.style.transform = 'scale(0.95)';
        setTimeout(() => {
            btn.style.transform = '';
            btn.textContent = 'Interact';
        }, 1000);
    });
});
