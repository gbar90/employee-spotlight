from flask import Flask, render_template, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
import random
from datetime import datetime
import os
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or "a secret key"

database_url = os.environ.get("DATABASE_URL")
logger.info(f"DATABASE_URL present: {database_url is not None}")
if database_url:
    host_part = database_url.split('@')[1].split('/')[0] if '@' in database_url else 'unknown'
    logger.info(f"DATABASE_URL host: {host_part}")

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}
db.init_app(app)


class Winner(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    win_date = db.Column(db.DateTime, default=datetime.utcnow)
    deleted = db.Column(db.Boolean, default=False)


def init_db():
    try:
        db.create_all()
    except Exception as e:
        print(f"Database initialization warning: {e}")

with app.app_context():
    init_db()


employees = [
    "Ken", "Bert", "Gianfranco", "Max", "G", "Andrew", "Jake", "Rui", "Andre"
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
        
        new_winner = Winner(name=winner_name, win_date=datetime.utcnow())
        db.session.add(new_winner)
        db.session.commit()
        
        return jsonify({'status': 'success', 'message': f'{winner_name} added to leaderboard!'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Database unavailable', 'message': str(e)}), 503


@app.route('/leaderboard')
def get_leaderboard():
    try:
        leaderboard = db.session.query(
            Winner.name,
            db.func.count(Winner.id).label('wins'),
            db.func.max(Winner.win_date).label('last_win')
        ).filter(Winner.deleted == False).group_by(Winner.name).order_by(db.desc('wins')).all()
        
        result = [
            {
                'name': entry.name,
                'wins': entry.wins,
                'last_win': entry.last_win.strftime('%B %d, %Y') if entry.last_win else None
            }
            for entry in leaderboard
        ]
        
        return jsonify(result)
    except Exception as e:
        return jsonify([])


@app.route('/reset_leaderboard', methods=['POST'])
def reset_leaderboard():
    try:
        Winner.query.update({Winner.deleted: True})
        db.session.commit()
        return jsonify({'status': 'success', 'message': 'Leaderboard has been reset'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Database unavailable', 'message': str(e)}), 503


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
