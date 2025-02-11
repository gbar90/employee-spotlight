
document.addEventListener('DOMContentLoaded', function() {
    const selectButton = document.getElementById('select-button');
    const winnerName = document.getElementById('winner-name');
    const winnerQuote = document.getElementById('winner-quote');
    const winnerDate = document.getElementById('winner-date');
    const winnersHistory = document.getElementById('winners-history');
    const employeeList = document.getElementById('employee-list');
    const addEmployeeBtn = document.getElementById('add-employee');
    
    let isSelecting = false;

    function showConfetti() {
        confetti({
            particleCount: 100,
            spread: 70,
            origin: { y: 0.6 }
        });
    }

    function updateWinnersList(name, quote, timestamp) {
        const li = document.createElement('li');
        li.className = 'list-group-item';
        li.innerHTML = `
            <strong>${name}</strong>
            <p class="mb-1 text-muted">${quote}</p>
            <small class="text-muted">${timestamp}</small>
        `;
        
        winnersHistory.insertBefore(li, winnersHistory.firstChild);
        if (winnersHistory.children.length > 10) {
            winnersHistory.removeChild(winnersHistory.lastChild);
        }
    }

    function animateSelection() {
        const employees = Array.from(document.querySelectorAll('#employee-list .list-group-item span'))
            .map(item => item.textContent.trim());
        let counter = 0;
        const duration = 2000;
        const interval = 100;
        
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

    // Team Management
    function updateTeam() {
        const employees = Array.from(document.querySelectorAll('#employee-list .list-group-item span'))
            .map(item => item.textContent.trim());
        
        fetch('/update_team', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ employees }),
        });
    }

    addEmployeeBtn.addEventListener('click', function() {
        const name = prompt('Enter employee name:');
        if (name && name.trim()) {
            const li = document.createElement('li');
            li.className = 'list-group-item d-flex justify-content-between align-items-center';
            li.innerHTML = `
                <span>${name.trim()}</span>
                <button class="btn btn-danger btn-sm remove-employee">Remove</button>
            `;
            employeeList.appendChild(li);
            updateTeam();
        }
    });

    employeeList.addEventListener('click', function(e) {
        if (e.target.classList.contains('remove-employee')) {
            if (confirm('Are you sure you want to remove this employee?')) {
                e.target.closest('.list-group-item').remove();
                updateTeam();
            }
        }
    });

    selectButton.addEventListener('click', async function() {
        if (isSelecting) return;
        isSelecting = true;
        
        selectButton.disabled = true;
        winnerDate.textContent = '';
        winnerQuote.textContent = '';
        
        try {
            await animateSelection();
            
            const response = await fetch('/select_winner');
            const data = await response.json();
            
            if (response.ok) {
                winnerName.textContent = data.winner;
                winnerQuote.textContent = data.quote;
                winnerDate.textContent = data.timestamp;
                
                winnerName.classList.add('winner-highlight');
                setTimeout(() => {
                    winnerName.classList.remove('winner-highlight');
                }, 1000);
                
                showConfetti();
                
                updateWinnersList(data.winner, data.quote, data.timestamp);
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
