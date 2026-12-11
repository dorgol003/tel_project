import requests

BASE_URL = 'http://127.0.0.1:8000'


def get_movie_info_by_id(movie_id):
    url = f'{BASE_URL}/movies/{movie_id}'
    try:
        response = requests.get(url, timeout=10)
    except:
        return 'ERROR'
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        if 'error' in response:
            return 'ERROR'
        title = response.get('title', 'نامشخص')
        country = response.get('country', 'نامشخص')
        year = response.get('year', 'نامشخص')
        imdb_rate = response.get('imdb_rating', 'نامشخص')
        return (title, country, year, imdb_rate)


def get_movie_info_by_name(movie_name):
    url = f'{BASE_URL}/movies'
    try:
        response = requests.get(url, timeout=10)
    except:
        return 'ERROR'
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        movies = response.get('movies', [])
        
        for movie in movies:
            if movie_name.lower() in movie['title'].lower():
                title = movie.get('title', 'نامشخص')
                year = movie.get('year', 'نامشخص')
                country = movie.get('country', 'نامشخص')
                imdb_rate = movie.get('imdb_rating', 'نامشخص')
                return (title, country, year, imdb_rate)
        
        return 'ERROR'