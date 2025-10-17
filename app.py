# app.py
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3, datetime, os

DB         = 'emeraid.db'   # will be created automatically
STATIC_DIR = 'static'

app = Flask(__name__, static_folder=STATIC_DIR)
CORS(app)  # allow JS from any origin (safe for local demo)

# ---------- create table once ----------
def init_db():
    with sqlite3.connect(DB) as con:
        con.execute('''
            CREATE TABLE IF NOT EXISTS reports(
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                name     TEXT,
                phone    TEXT,
                location TEXT,
                issue    TEXT,
                created  TEXT
            )
        ''')
        con.commit()

# ---------- REST endpoint ----------
@app.route('/report', methods=['POST'])
def report():
    data = request.get_json(force=True)
    now  = datetime.datetime.utcnow().isoformat(timespec='seconds') + 'Z'
    with sqlite3.connect(DB) as con:
        con.execute(
            "INSERT INTO reports(name,phone,location,issue,created) VALUES (?,?,?,?,?)",
            (data.get('name',''), data.get('phone',''), data.get('location',''),
             data.get('issue',''), now)
        )
        con.commit()
    return jsonify({'status':'received'}), 201

# ---------- serve static files ----------
@app.route('/')
def root():
    return send_from_directory(STATIC_DIR, 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory(STATIC_DIR, path)

# ---------- start ----------
if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)