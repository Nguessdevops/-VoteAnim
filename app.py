from flask import Flask, render_template, request, jsonify
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        database=os.environ.get('DB_NAME', 'votedb'),
        user=os.environ.get('DB_USER', 'admin'),
        password=os.environ.get('DB_PASSWORD', 'password')
    )
    return conn

def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS votes (
            id SERIAL PRIMARY KEY,
            animal VARCHAR(10) NOT NULL,
            vote_count INTEGER DEFAULT 1
        )
    ''')
    animals = ['chat', 'chien']
    for animal in animals:
        cur.execute("INSERT INTO votes (animal, vote_count) SELECT %s, 0 WHERE NOT EXISTS (SELECT 1 FROM votes WHERE animal = %s)", (animal, animal))
    conn.commit()
    cur.close()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/vote/<animal>', methods=['POST'])
def vote(animal):
    if animal not in ['chat', 'chien']:
        return jsonify({'error': 'Animal non valide'}), 400
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("UPDATE votes SET vote_count = vote_count + 1 WHERE animal = %s", (animal,))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'success': True, 'message': f'Vote pour {animal} enregistré !'})

@app.route('/results')
def results():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT animal, vote_count FROM votes")
    votes = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify({animal: count for animal, count in votes})

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
