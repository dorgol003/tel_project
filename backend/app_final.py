from fastapi_offline import FastAPIOffline
from pydantic import BaseModel
import app_db_final as app_db

app = FastAPIOffline()

app_db.create_table()


class MovieInput(BaseModel):
    title: str
    year: str = ''
    country: str = ''
    imdb_rating: str = ''
    poster: str = ''


@app.get('/')
def get_home():
    return {'HELLO': 'MOVIE API'}


@app.get('/movies')
def get_all_movies():
    rows = app_db.get_all_movies()
    movies = []
    for r in rows:
        movies.append({
            'id': r[0],
            'title': r[1],
            'year': r[2],
            'country': r[3],
            'imdb_rating': r[4],
            'poster': r[5]
        })
    return {'movies': movies}


@app.get('/movies/{movie_id}')
def get_movie(movie_id: int):
    row = app_db.get_movie_by_id(movie_id)
    if not row:
        return {'error': 'Movie not found'}
    return {
        'id': row[0],
        'title': row[1],
        'year': row[2],
        'country': row[3],
        'imdb_rating': row[4],
        'poster': row[5]
    }


@app.post('/movies')
def add_movie(movie: MovieInput):
    new_id = app_db.insert_movie(
        movie.title, movie.year, movie.country,
        movie.imdb_rating, movie.poster
    )
    return {'message': 'Movie added', 'id': new_id}


@app.put('/movies/{movie_id}')
def update_movie(movie_id: int, movie: MovieInput):
    affected = app_db.update_movie(
        movie_id, movie.title, movie.year, movie.country,
        movie.imdb_rating, movie.poster
    )
    if affected == 0:
        return {'error': 'Movie not found'}
    return {'message': 'Movie updated', 'id': movie_id}


@app.delete('/movies/{movie_id}')
def delete_movie(movie_id: int):
    affected = app_db.delete_movie(movie_id)
    if affected == 0:
        return {'error': 'Movie not found'}
    return {'message': 'Movie deleted', 'id': movie_id}