def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    all_score = []
    for movie in movies:
        score_per_movie = sum([x*y for x, y in zip(movie, taste)])
        all_score.append(score_per_movie)
    return all_score
