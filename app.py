'''from flask import Flask, render_template, request, jsonify
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load dataset
movies = pd.read_csv("movie.csv")

# Keep required columns
movies = movies[['title', 'genres']]

# Remove null values
movies.dropna(inplace=True)

# Convert genres into vectors
vectorizer = TfidfVectorizer(stop_words='english')

genre_matrix = vectorizer.fit_transform(
    movies['genres']
)

# Calculate similarity
similarity = cosine_similarity(genre_matrix)


def recommend(movie_name):

    movie_name = movie_name.lower()

    movie_index = None

    for index, title in enumerate(movies['title']):

        if title.lower() == movie_name:
            movie_index = index
            break

    if movie_index is None:
        return []

    scores = list(
        enumerate(similarity[movie_index])
    )

    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    recommended_movies = []

    for movie in scores[1:6]:

        title = movies.iloc[movie[0]].title

        recommended_movies.append(title)

    return recommended_movies


@app.route('/')
def home():

    movie_list = movies['title'].tolist()

    return render_template(
        'index.html',
        movies=movie_list
    )


@app.route('/recommend', methods=['POST'])
def get_recommendations():

    data = request.get_json()

    movie_name = data['movie']

    recommendations = recommend(movie_name)

    return jsonify(recommendations)


if __name__ == '__main__':
    app.run(debug=True)
'''

from flask import Flask, render_template, request, jsonify

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

app = Flask(__name__)

# =========================
# LOAD DATASET
# =========================

movies = pd.read_csv("movie.csv")

movies = movies[['title', 'genres']]

movies.dropna(inplace=True)

# =========================
# CONVERT GENRES TO VECTORS
# =========================

vectorizer = TfidfVectorizer(
    stop_words='english'
)

genre_matrix = vectorizer.fit_transform(
    movies['genres']
)

# =========================
# KMEANS CLUSTERING
# =========================

kmeans = KMeans(
    n_clusters=5,
    random_state=42
)

movies['cluster'] = kmeans.fit_predict(
    genre_matrix
)

# =========================
# RECOMMEND FUNCTION
# =========================

def recommend(movie_name):

    movie_name = movie_name.lower()

    movie = movies[
        movies['title'].str.lower() == movie_name
    ]

    if movie.empty:
        return []

    cluster = movie.iloc[0]['cluster']

    recommendations = movies[
        (movies['cluster'] == cluster) &
        (movies['title'].str.lower() != movie_name)
    ]

    return recommendations['title'].head(5).tolist()

# =========================
# ROUTES
# =========================

@app.route('/')
def home():

    movie_list = movies['title'].tolist()

    return render_template(
        'index.html',
        movies=movie_list
    )

@app.route('/recommend', methods=['POST'])
def get_recommendations():

    data = request.get_json()

    movie_name = data['movie']

    recommendations = recommend(movie_name)

    return jsonify(recommendations)

# =========================
# RUN APP
# =========================

if __name__ == '__main__':
    app.run(debug=True)