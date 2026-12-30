import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("movies.csv")

movies = movies.dropna(subset=["title"])
movies = movies.reset_index(drop=True)

movies["genre"] = movies["genre"].fillna("")
movies["description"] = movies["description"].fillna("")

movies["features"] = (
    movies["genre"] + " " + movies["description"]
)

tfidf = TfidfVectorizer()

matrix = tfidf.fit_transform(movies["features"])

similarity = cosine_similarity(matrix)


def recommend(movie_name):

    matches = movies[
        movies["title"].str.lower() == movie_name.lower()
    ]

    if matches.empty:
        return []

    index = matches.index[0]

    scores = list(enumerate(similarity[index]))

    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = []

    for i, score in scores:
        if i != index:
            recommendations.append(movies.iloc[i]["title"])

        if len(recommendations) == 5:
            break

    return recommendations
