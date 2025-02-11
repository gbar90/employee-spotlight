document.addEventListener('DOMContentLoaded', function() {
    const selectButton = document.getElementById('select-button');
    const winnerName = document.getElementById('winner-name');
    const winnerDate = document.getElementById('winner-date');
    const winnersHistory = document.getElementById('winners-history');
    
    let isSelecting = false;

    function showConfetti() {
        confetti({
            particleCount: 100,
            spread: 70,
            origin: { y: 0.6 }
        });
    }

    function updateWinnersList(name, timestamp) {
        const li = document.createElement('li');
        li.className = 'list-group-item';
        li.innerHTML = `
            <strong>${name}</strong>
            <br>
            <small class="text-muted">${timestamp}</small>
        `;
        
        winnersHistory.insertBefore(li, winnersHistory.firstChild);
        if (winnersHistory.children.length > 10) {
            winnersHistory.removeChild(winnersHistory.lastChild);
        }
    }

    function animateSelection() {
        const employees = Array.from(document.querySelectorAll('.list-group-item'))
            .map(item => item.textContent.trim());
        let counter = 0;
        const duration = 2000; // 2 seconds
        const interval = 100; // 100ms between updates
        
        return new Promise((resolve) => {
            const animation = setInterval(() => {
                const randomName = employees[Math.floor(Math.random() * employees.length)];
                winnerName.textContent = randomName;
                counter += interval;
                
                if (counter >= duration) {
                    clearInterval(animation);
                    resolve();
                }
            }, interval);
        });
    }

    selectButton.addEventListener('click', async function() {
        if (isSelecting) return;
        isSelecting = true;
        
        selectButton.disabled = true;
        winnerDate.textContent = '';
        
        try {
            // Animate selection
            await animateSelection();
            
            // Get actual winner
            const response = await fetch('/select_winner');
            const data = await response.json();
            
            if (response.ok) {
                winnerName.textContent = data.winner;
                winnerDate.textContent = data.timestamp;
                
                // Add winner highlight animation
                winnerName.classList.add('winner-highlight');
                setTimeout(() => {
                    winnerName.classList.remove('winner-highlight');
                }, 1000);
                
                // Show confetti
                showConfetti();
                
                // Update winners list
                updateWinnersList(data.winner, data.timestamp);
            } else {
                winnerName.textContent = 'Error selecting winner';
            }
        } catch (error) {
            winnerName.textContent = 'Error selecting winner';
            console.error('Error:', error);
        } finally {
            selectButton.disabled = false;
            isSelecting = false;
        }
    });
});
