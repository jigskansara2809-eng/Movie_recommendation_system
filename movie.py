import streamlit as st
import pickle
import pandas as pd
import requests

API_KEY = "d53dabd1f19a6ce996495a02612de694"

def fetch_poster(movie_id):
    r = requests.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}",
        params={"api_key": API_KEY},
        timeout=5
    )

    path = r.json().get("poster_path")

    if path:
        return "https://image.tmdb.org/t/p/w500/" + path

    return None


def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movie = []
    posters = []
    names = []

    for i in movies_list:
        recommended_movie.append(movies.iloc[i[0]].title)
        names.append(movies.iloc[i[0]]["title"])
        movie_id = movies.iloc[i[0]].movie_id

        posters.append(fetch_poster(movie_id))

    return recommended_movie, posters


movie_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movie_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title("Movie recommendation system")

Selected_movie_name = st.selectbox(
    "Select Movie to recommend",
    movies["title"].values
)

if st.button("Recommend"):
    names, posters = recommend(Selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(names[0])
        if posters[0]:
            st.image(posters[0])

    with col2:
        st.text(names[1])
        if posters[1]:
            st.image(posters[1])

    with col3:
        st.text(names[2])
        if posters[2]:
            st.image(posters[2])

    with col4:
        st.text(names[3])
        if posters[3]:
            st.image(posters[3])

    with col5:
        st.text(names[4])
        if posters[4]:
            st.image(posters[4])









