
document.addEventListener('DOMContentLoaded', function() {
    const selectButton = document.getElementById('select-button');
    const winnerName = document.getElementById('winner-name');
    const winnerQuote = document.getElementById('winner-quote');
    const employeeList = document.getElementById('employee-list');
    const addEmployeeBtn = document.getElementById('add-employee');
    const addToLeaderboardBtn = document.getElementById('add-to-leaderboard');
    const leaderboardBody = document.getElementById('leaderboard-body');
    const noWinnersMessage = document.getElementById('no-winners-message');
    const leaderboardTab = document.getElementById('leaderboard-tab');
    
    let isSelecting = false;
    let currentWinner = null;

    function showConfetti() {
        confetti({
            particleCount: 100,
            spread: 70,
            origin: { y: 0.6 }
        });
    }

    function displayWinner(name, quote) {
        if (winnerName) winnerName.textContent = name;
        if (winnerQuote) winnerQuote.textContent = quote;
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

    async function loadLeaderboard() {
        try {
            const response = await fetch('/leaderboard');
            const data = await response.json();
            
            leaderboardBody.innerHTML = '';
            
            if (data.length === 0) {
                noWinnersMessage.style.display = 'block';
                document.querySelector('#leaderboard-content table').style.display = 'none';
            } else {
                noWinnersMessage.style.display = 'none';
                document.querySelector('#leaderboard-content table').style.display = 'table';
                
                data.forEach((entry, index) => {
                    const row = document.createElement('tr');
                    let rankBadge = '';
                    if (index === 0) rankBadge = '<i class="bi bi-trophy-fill text-warning"></i>';
                    else if (index === 1) rankBadge = '<i class="bi bi-trophy-fill text-secondary"></i>';
                    else if (index === 2) rankBadge = '<i class="bi bi-trophy-fill" style="color: #cd7f32;"></i>';
                    
                    row.innerHTML = `
                        <td>${rankBadge} ${index + 1}</td>
                        <td>${entry.name}</td>
                        <td><span class="badge bg-primary">${entry.wins}</span></td>
                        <td>${entry.last_win || 'N/A'}</td>
                    `;
                    leaderboardBody.appendChild(row);
                });
            }
        } catch (error) {
            console.error('Error loading leaderboard:', error);
        }
    }

    async function addToLeaderboard(name) {
        try {
            const response = await fetch('/add_to_leaderboard', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ name }),
            });
            
            const data = await response.json();
            
            if (response.ok) {
                addToLeaderboardBtn.disabled = true;
                addToLeaderboardBtn.innerHTML = '<i class="bi bi-check-circle me-1"></i> Added!';
                showConfetti();
                loadLeaderboard();
            } else {
                addToLeaderboardBtn.disabled = true;
                addToLeaderboardBtn.innerHTML = '<i class="bi bi-exclamation-circle me-1"></i> Unavailable';
                console.error('Error adding to leaderboard:', data);
            }
        } catch (error) {
            console.error('Error:', error);
        }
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

    addToLeaderboardBtn.addEventListener('click', function() {
        if (currentWinner) {
            addToLeaderboard(currentWinner);
        }
    });

    leaderboardTab.addEventListener('click', function() {
        loadLeaderboard();
    });

    const secretResetBtn = document.getElementById('secret-reset-btn');
    const confirmResetBtn = document.getElementById('confirm-reset');
    const resetModal = new bootstrap.Modal(document.getElementById('resetModal'));
    
    const bertWarningModal = new bootstrap.Modal(document.getElementById('bertWarningModal'));
    const acceptRiskCheckbox = document.getElementById('acceptRiskCheckbox');
    const confirmSelectionBtn = document.getElementById('confirm-selection');

    secretResetBtn.addEventListener('click', function() {
        resetModal.show();
    });

    confirmResetBtn.addEventListener('click', async function() {
        try {
            const response = await fetch('/reset_leaderboard', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
            });
            
            if (response.ok) {
                resetModal.hide();
                loadLeaderboard();
            }
        } catch (error) {
            console.error('Error resetting leaderboard:', error);
        }
    });

    acceptRiskCheckbox.addEventListener('change', function() {
        confirmSelectionBtn.disabled = !this.checked;
    });

    document.getElementById('bertWarningModal').addEventListener('hidden.bs.modal', function() {
        acceptRiskCheckbox.checked = false;
        confirmSelectionBtn.disabled = true;
    });

    async function performWinnerSelection() {
        isSelecting = true;
        selectButton.disabled = true;
        winnerQuote.textContent = '';
        addToLeaderboardBtn.style.display = 'none';
        currentWinner = null;
        
        try {
            await animateSelection();
            
            const response = await fetch('/select_winner');
            const data = await response.json();
            
            if (response.ok && data.winner && data.quote) {
                displayWinner(data.winner, data.quote);
                currentWinner = data.winner;
                
                addToLeaderboardBtn.style.display = 'inline-block';
                addToLeaderboardBtn.disabled = false;
                addToLeaderboardBtn.innerHTML = '<i class="bi bi-plus-circle me-1"></i> Add to Leaderboard';
                
                if (winnerName) {
                    winnerName.classList.add('winner-highlight');
                    setTimeout(() => {
                        winnerName.classList.remove('winner-highlight');
                    }, 1000);
                }
                
                showConfetti();
            } else {
                if (winnerName) winnerName.textContent = 'Error selecting winner';
                console.error('Failed to select winner:', data);
            }
        } catch (error) {
            if (winnerName) winnerName.textContent = 'Error selecting winner';
            console.error('Error:', error);
        } finally {
            selectButton.disabled = false;
            isSelecting = false;
        }
    }

    selectButton.addEventListener('click', function() {
        if (isSelecting) return;
        bertWarningModal.show();
    });

    confirmSelectionBtn.addEventListener('click', function() {
        bertWarningModal.hide();
        performWinnerSelection();
    });

    const darkModeToggle = document.getElementById('dark-mode-toggle');
    const darkModeIcon = darkModeToggle.querySelector('i');
    
    const savedTheme = localStorage.getItem('theme') || 'light';
    document.documentElement.setAttribute('data-bs-theme', savedTheme);
    if (savedTheme === 'dark') {
        darkModeIcon.classList.remove('bi-moon-fill');
        darkModeIcon.classList.add('bi-sun-fill');
    }

    darkModeToggle.addEventListener('click', function() {
        const current = document.documentElement.getAttribute('data-bs-theme');
        const next = current === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-bs-theme', next);
        localStorage.setItem('theme', next);
        
        if (next === 'dark') {
            darkModeIcon.classList.remove('bi-moon-fill');
            darkModeIcon.classList.add('bi-sun-fill');
        } else {
            darkModeIcon.classList.remove('bi-sun-fill');
            darkModeIcon.classList.add('bi-moon-fill');
        }
    });

    loadLeaderboard();
});
