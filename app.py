from flask import Flask, render_template, jsonify, request
from replit import db
import random
from datetime import datetime
import os
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or "a secret key"

logger.info("Using ReplDB Key-Value storage for leaderboard")


def get_leaderboard_data():
    try:
        data = db.get("leaderboard", {})
        if hasattr(data, 'value'):
            return dict(data.value)
        return dict(data) if data else {}
    except Exception as e:
        logger.error(f"Error getting leaderboard: {e}")
        return {}


def save_leaderboard_data(data):
    try:
        db["leaderboard"] = dict(data)
        return True
    except Exception as e:
        logger.error(f"Error saving leaderboard: {e}")
        return False


employees = [
    "Ken", "Bert", "Gianfranco", "Max", "G", "Andrew", "Jake", "Rui", "Andre", "Oscar", "Mariana", "Bryson", "Rob"
]

winners_history = []

achievement_quotes = [
    "Consumes enough coffee daily to keep the whole office awake for a week.",
    "Desk setup so fancy, we're all questioning our life choices.",
    "Tech issues mysteriously vanish when they arrive.",
    "Has more hidden snacks than a convenience store.",
    "Always testing or tasting the next big breakthrough in food tech.",
    "Expert at fitting their lunch into an already overstuffed company fridge.",
    "First to volunteer as a 'taste tester'—whether it's necessary or not.",
    "Secretly running an underground snack-trading economy in the office.",
    "Has an emotional support water bottle larger than their laptop.",
    "Can solve any problem—except deciding what to order for lunch.",
    "Has a personal vendetta against slow Wi-Fi.",
    "Never seen without at least 12 different tabs open.",
    "Knows every keyboard shortcut… but refuses to share them.",
    "Could lead a TED Talk on office printer troubleshooting.",
    "Their to-do list has a to-do list.",
    "Their work setup is so advanced, NASA might be taking notes."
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

    if len(winners_history) > 10:
        winners_history.pop()

    return jsonify({'winner': winner, 'quote': quote})


@app.route('/add_to_leaderboard', methods=['POST'])
def add_to_leaderboard():
    try:
        data = request.json
        winner_name = data.get('name')
        
        if not winner_name:
            return jsonify({'error': 'No winner name provided'}), 400
        
        leaderboard = get_leaderboard_data()
        
        if winner_name in leaderboard:
            leaderboard[winner_name]['wins'] += 1
            leaderboard[winner_name]['last_win'] = datetime.utcnow().isoformat()
        else:
            leaderboard[winner_name] = {
                'wins': 1,
                'last_win': datetime.utcnow().isoformat()
            }
        
        if save_leaderboard_data(leaderboard):
            return jsonify({'status': 'success', 'message': f'{winner_name} added to leaderboard!'})
        else:
            return jsonify({'error': 'Storage unavailable', 'message': 'Could not save to leaderboard'}), 503
    except Exception as e:
        logger.error(f"Error adding to leaderboard: {e}")
        return jsonify({'error': 'Storage unavailable', 'message': str(e)}), 503


@app.route('/leaderboard')
def get_leaderboard():
    try:
        leaderboard = get_leaderboard_data()
        
        result = []
        for name, data in leaderboard.items():
            last_win = data.get('last_win')
            if last_win:
                try:
                    last_win_date = datetime.fromisoformat(last_win)
                    last_win_formatted = last_win_date.strftime('%B %d, %Y')
                except:
                    last_win_formatted = last_win
            else:
                last_win_formatted = None
                
            result.append({
                'name': name,
                'wins': data.get('wins', 0),
                'last_win': last_win_formatted
            })
        
        result.sort(key=lambda x: x['wins'], reverse=True)
        
        return jsonify(result)
    except Exception as e:
        logger.error(f"Error getting leaderboard: {e}")
        return jsonify([])


@app.route('/reset_leaderboard', methods=['POST'])
def reset_leaderboard():
    try:
        db["leaderboard"] = {}
        return jsonify({'status': 'success', 'message': 'Leaderboard has been reset'})
    except Exception as e:
        logger.error(f"Error resetting leaderboard: {e}")
        return jsonify({'error': 'Storage unavailable', 'message': str(e)}), 503


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
