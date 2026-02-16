import pickle
import streamlit as st
import requests
import pandas as pd

# ===== LOAD PICKLES =====
with open('movies.pkl', 'rb') as f:
    movies_list = pickle.load(f)

# Convert back to DataFrame
movies = pd.DataFrame(movies_list)

with open('similarity.pkl', 'rb') as f:
    similarity = pickle.load(f)

# ===== TMDB API DETAILS =====
API_KEY = "8265bd1679663a7ea12ac168da84d2e8"  # replace with your TMDB API key
BASE_URL = "https://api.themoviedb.org/3/movie/{}?api_key={}&language=en-US"

def fetch_poster(movie_id):
    try:
        data = requests.get(BASE_URL.format(movie_id, API_KEY)).json()
        poster_path = data.get('poster_path')
        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path
        return ""
    except:
        return ""

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    recommended_names = []
    recommended_posters = []

    for i in distances[1:6]:
        recommended_names.append(movies.iloc[i[0]].title)
        movie_id = movies.iloc[i[0]].movie_id
        recommended_posters.append(fetch_poster(movie_id))
    
    return recommended_names, recommended_posters

st.title("🎬 Movie Recommender System with Posters")

selected_movie = st.selectbox("Select a movie", movies['title'].values)

if st.button("Recommend"):
    names, posters = recommend(selected_movie)
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        if poster:
            col.image(poster, width=200)  # set width instead of use_column_width
        else:
            col.write("No poster available")
        col.caption(name)  # title below the poster