from pathlib import Path
import streamlit as st
from recommender import MovieRecommender

st.set_page_config(page_title="CineMatch | Movie Recommender", page_icon="🎬", layout="wide")
DATA_PATH = Path(__file__).with_name("movies.csv")
recommender = MovieRecommender.from_csv(DATA_PATH)

st.markdown("""
<style>
.block-container {max-width: 1120px; padding-top: 2rem;}
.hero {padding: 1.6rem 1.8rem; border-radius: 18px; background:linear-gradient(120deg,#312e81,#7c3aed);color:white;margin-bottom:1.2rem;}
.hero h1 {color:white;margin:0;}
.hero p {color:#ede9fe;margin:.45rem 0 0;}
.movie-card {padding:1rem 1.1rem;border:1px solid rgba(128,128,128,.3);border-radius:14px;margin:.55rem 0;}
.muted {opacity:.72;font-size:.9rem;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🎬 CineMatch</h1><p>Discover your next favourite film with content-based AI recommendations.</p></div>', unsafe_allow_html=True)
st.write("Pick a movie you enjoy. CineMatch compares its story, genres, keywords, cast and director with the catalogue.")

with st.sidebar:
    st.header("Personalize")
    all_genres = sorted({
        genre.strip()
        for value in recommender.movies["genres"]
        for genre in str(value).split("|") if genre.strip()
    })
    preferred = st.multiselect("Genres you prefer (optional)", all_genres)
    count = st.slider("Number of recommendations", 3, 10, 5)
    st.caption("Genre preferences move matching films higher in the results.")

col1, col2 = st.columns([2, 1])
with col1:
    selected = st.selectbox("Choose a movie", recommender.titles(), index=0)
with col2:
    st.metric("Movies in catalogue", len(recommender.movies))

if st.button("✨ Find recommendations", type="primary", use_container_width=True):
    results = recommender.recommend(selected, count, preferred)
    st.session_state.recommendations = results
    st.session_state.source_movie = selected

if "recommendations" in st.session_state:
    st.markdown(f"### Because you liked *{st.session_state.source_movie}*")
    for rank, (_, movie) in enumerate(st.session_state.recommendations.iterrows(), start=1):
        score = max(0.0, min(1.0, float(movie["similarity"])))
        with st.container(border=True):
            left, right = st.columns([5, 1])
            with left:
                st.markdown(f"**{rank}. {movie['title']}**")
                st.caption(f"{movie['genres'].replace('|', ' · ')}")
                st.write(movie["overview"])
                st.caption(f"Director: {movie['director']}  |  Cast: {movie['cast']}")
            with right:
                st.metric("Match", f"{score * 100:.0f}%")
                st.progress(score)
    st.caption("Match percentage is a relative text-similarity score, not a prediction of personal ratings.")
else:
    st.info("Select a movie and click **Find recommendations** to get started.")
    st.markdown("#### Try popular picks")
    st.write("The catalogue includes action, animation, comedy, drama, fantasy, science fiction, thriller and more.")
