import streamlit as st
from recommend import movies, recommend

st.set_page_config(
    page_title="MovieFlix",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #141414;
    color: white;
}

h1, h2, h3 {
    color: white;
}

.stButton > button {
    background-color: #e50914;
    color: white;
    border-radius: 6px;
}
</style>
""", unsafe_allow_html=True)

st.title("🎬 MOVIEFLIX")
st.subheader("Discover Your Next Favorite Movie")

selected_movie = st.selectbox(
    "Choose a Movie",
    movies["title"].tolist()
)

if st.button("Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended For You")

    if recommendations:
        columns = st.columns(
            min(5, len(recommendations))
        )

        for index, movie in enumerate(recommendations):
            with columns[index % len(columns)]:
                st.markdown("### 🎬")
                st.write(movie)
    else:
        st.warning("No recommendations found.")