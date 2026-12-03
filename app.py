from flask import Flask, render_template, jsonify
import requests, sqlite3

app = Flask(__name__)

# Database create pannu
def init_db():
    conn = sqlite3.connect('quotes.db')
    conn.execute('CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY, quote TEXT, author TEXT)')
    conn.close()

init_db()

@app.route('/')
def home():
    conn = sqlite3.connect('quotes.db')
    history = conn.execute('SELECT quote, author FROM history ORDER BY id DESC LIMIT 10').fetchall()
    conn.close()
    return render_template('index.html', history=history)

@app.route('/new-quote')
def new_quote():
    try:
        data = requests.get('https://dummyjson.com/quotes/random', timeout=5).json()
        quote = data['quote']
        author = data['author']
    except:
        quote = "The best way to predict the future is to create it."
        author = "Abraham Lincoln"

    conn = sqlite3.connect('quotes.db')
    conn.execute('INSERT INTO history (quote, author) VALUES (?, ?)', (quote, author))
    conn.commit()
    conn.close()
    return jsonify({'quote': quote, 'author': author})

if __name__ == '__main__':
    app.run(debug=True)