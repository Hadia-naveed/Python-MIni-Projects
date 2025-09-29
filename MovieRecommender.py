def RecomendFunc(genre):
    movies = {
        "Inception": {"genre": "Sci-Fi", "rating": 8.8},
        "The Dark Knight": {"genre": "Action", "rating": 9.0},
        "Interstellar": {"genre": "Sci-Fi", "rating": 8.6},
        "Titanic": {"genre": "Romance", "rating": 7.9},
        "The Notebook": {"genre": "Romance", "rating": 7.8},
        "Avengers: Endgame": {"genre": "Action", "rating": 8.4},
        "Coco": {"genre": "Animation", "rating": 8.4},
        "Toy Story": {"genre": "Animation", "rating": 8.3}
    }


    best_movie=None
    ratings=0

    for name,info in movies.items():
        if info["genre"].lower()==genre.lower():
            if ratings<info['rating']:
                best_movie=name
                ratings=info['rating']


    if best_movie:
        print(f"{best_movie} is the best movie of genre {genre} with ratings of {ratings}")
    else:
        print(f"No movie found on genre {genre}")
if __name__ == "__main__":
    genre =input('Enter the genre of movie you want to watch:')
    RecomendFunc(genre)