# indexing
import sqlite3
import logging

class Indexing:
    @staticmethod
    def create_database():
        try:
            conn = sqlite3.connect('search_index.db')
            cursor = conn.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS pages
                            (id INTEGER PRIMARY KEY, title TEXT, content TEXT, url TEXT)''')
            conn.commit()
            conn.close()
        except sqlite3.Error as e:
            logging.error(f"Error creating database: {e}")

    @staticmethod
    def save_to_database(title, content, url):
        try:
            conn = sqlite3.connect('search_index.db')
            cursor = conn.cursor()
            # Ensure content is stored as a single string
            content_str = ' '.join(content)
            cursor.execute('''INSERT INTO pages (title, content, url) VALUES (?, ?, ?)''', (title, content_str, url))
            conn.commit()
            conn.close()
        except sqlite3.Error as e:
            logging.error(f"Error saving data to database: {e}")

Indexing.create_database()