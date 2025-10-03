from flask import Flask, render_template, jsonify, request
import random
from datetime import datetime

app = Flask(__name__)

# Store employees and winners in memory
employees = ["Ken", "Bert", "Gianfranco", "Max", "G", "Andrew", "Vic", "Andre"]

winners_history = []

achievement_quotes = [
    "As long as it isn't Bert, we're good."  #, 
    #"Consumes enough coffee daily to keep the whole office awake for a week.",
    #"Desk setup so fancy, we're all questioning our life choices.",
    #"Tech issues mysteriously vanish when they arrive.",
    #"Has more hidden snacks than a convenience store.",
    #"Always testing or tasting the next big breakthrough in food tech.",
    #"Expert at fitting their lunch into an already overstuffed company fridge.",
    #"First to volunteer as a 'taste tester'—whether it's necessary or not.",
    #"Secretly running an underground snack-trading economy in the office.",
    # "Has an emotional support water bottle larger than their laptop.",
    #"Can solve any problem—except deciding what to order for lunch.",
    #"Has a personal vendetta against slow Wi-Fi.",
    #"Never seen without at least 12 different tabs open.",
    #"Knows every keyboard shortcut… but refuses to share them.",
    #"Could lead a TED Talk on office printer troubleshooting.",
    #"Their to-do list has a to-do list.",
    #"Their work setup is so advanced, NASA might be taking notes."
]


@app.route('/update_team', methods=['POST'])
def update_team():
    global employees
    new_employees = request.json.get('employees', [])
    if new_employees:
        employees = new_employees
        return jsonify({'status': 'success', 'employees': employees})
    return jsonify({'error': 'Invalid data'}), 400


@app.route('/')
def index():
    return render_template('index.html',
                           employees=employees,
                           winners=winners_history)


@app.route('/select_winner')
def select_winner():
    if not employees:
        return jsonify({'error': 'No employees available'}), 400

    winner = random.choice(employees)
    quote = random.choice(achievement_quotes)
    winners_history.insert(0, {'name': winner, 'quote': quote})

    # Keep only last 10 winners
    if len(winners_history) > 10:
        winners_history.pop()

    return jsonify({'winner': winner, 'quote': quote})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
