from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# ── LOAD MODEL FILES ──────────────────────────────────────────────────────
# model.pkl contains the movies dataframe (id, title, tags)
# similarity.pkl contains the 1489x1489 cosine similarity matrix
# both are loaded once at startup and reused for every request

movies     = pickle.load(open('model.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

movie_list = movies['title'].tolist()                 # for dropdown in frontend

# ── RECOMMENDATION FUNCTION ───────────────────────────────────────────────
def get_recommendations(movie_title, n=20):
    matches = movies[movies['title'] == movie_title]
    if matches.empty:
        return []

    idx        = matches.index[0]
    sim_scores = list(enumerate(similarity[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:n+1]                    # skip self

    recommended = [movies.iloc[i]['title'] for i, _ in sim_scores]
    return recommended

# ── ROUTES ────────────────────────────────────────────────────────────────
@app.route('/')
def home():
    return render_template('index.html', movies=movie_list)

@app.route('/recommend', methods=['POST'])
def recommend():
    selected_movie   = request.form.get('movie')
    recommendations  = get_recommendations(selected_movie)
    return render_template(
        'index.html',
        movies=movie_list,
        selected=selected_movie,
        recommendations=recommendations
    )

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)