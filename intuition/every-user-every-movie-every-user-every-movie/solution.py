def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    all_score = []
    for movie in movies:
        score_per_movie = []
        for i in range(tastes.shape[1]):
            temp = sum([x*y for x,y in zip(movie, tastes[:,i])])
            score_per_movie.append(temp)
        all_score.append(score_per_movie)
    return all_score
