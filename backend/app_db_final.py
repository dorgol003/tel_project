import sqlite3

DB_NAME = 'MoviesData_FastAPI.db'


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn


def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            year TEXT,
            country TEXT,
            imdb_rating TEXT,
            poster TEXT
        )
    ''')
    conn.commit()
    conn.close()


def insert_movie(title, year, country, imdb_rate, poster=''):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO movies (title, year, country, imdb_rating, poster) VALUES (?, ?, ?, ?, ?)',
        (title, year, country, imdb_rate, poster)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def get_all_movies():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM movies')
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_movie_by_id(movie_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM movies WHERE id = ?', (movie_id,))
    row = cursor.fetchone()
    conn.close()
    return row


def update_movie(movie_id, title, year, country, imdb_rate, poster=''):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE movies SET title = ?, year = ?, country = ?, imdb_rating = ?, poster = ? WHERE id = ?',
        (title, year, country, imdb_rate, poster, movie_id)
    )
    conn.commit()
    affected = cursor.rowcount
    conn.close()
    return affected


def delete_movie(movie_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM movies WHERE id = ?', (movie_id,))
    conn.commit()
    affected = cursor.rowcount
    conn.close()
    return affected