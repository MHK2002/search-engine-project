# search_interface.py
from flask import Flask, request, render_template
import sqlite3
from indexing import Indexing

app = Flask(__name__)

Indexing.create_database()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search')
def search():
    query = request.args.get('query')
    if not query:
        return render_template('index.html', error="Please enter a search query.")
    
    # Process the search query and fetch results
    conn = sqlite3.connect('search_index.db')
    cursor = conn.cursor()
    cursor.execute('''SELECT * FROM pages WHERE title LIKE ? OR content LIKE ?''', ('%'+query+'%', '%'+query+'%'))
    results = cursor.fetchall()
    conn.close()

    return render_template('search_results.html', results=results)

if __name__ == '__main__':
    app.run(debug=True)
