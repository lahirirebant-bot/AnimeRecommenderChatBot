import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv

st.set_page_config(page_title="Anime Recommnder",layout="wide")

load_dotenv()
# Initialize the recommendation pipeline and cache it to avoid re-initialization on every interaction that can be time consuming.That means the pipeline will be initialized only once and the same instance will be used for subsequent requests.In simplelanguage it will store the pipeline instance in cache memory so that it can be reused without reloading or reinitializing it every time.
@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline()

pipeline = init_pipeline()

st.title("Anime Recommender System")

query = st.text_input("Enter your anime prefernces eg. : light hearted anime with school settings")
if query:
    with st.spinner("Fetching recommendations for you....."):
        response = pipeline.recommend(query)
        st.markdown("### Recommendations")
        st.write(response)

