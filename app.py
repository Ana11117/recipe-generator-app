import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.5-flash"  # same model as in your notebook

CUISINES = ["Any", "Indian", "Italian", "Mexican", "Chinese", "Thai",
            "Mediterranean", "American", "French", "Japanese"]
DIETS = ["Any", "Vegetarian", "Vegan", "Jain", "Eggetarian", "Gluten-free", "Non-vegetarian"]


@st.cache_resource
def get_client():
    # genai.Client() reads GEMINI_API_KEY / GOOGLE_API_KEY from the environment
    return genai.Client()


def generate_recipe(ingredients, cuisine, diet, max_words):
    prompt = f"""
    Generate ONE food recipe using these ingredients: {', '.join(ingredients)}
    Recipe should not be more than {max_words} words.
    Cuisine: {cuisine}
    Diet: {diet}
    Format in markdown: a recipe title, a short ingredients list, and numbered steps.
    Only use the given ingredients plus basic pantry items (water, oil, spices).
    """
    response = get_client().models.generate_content(model=MODEL, contents=prompt)
    return response.text


st.set_page_config(page_title="Recipe Generator", page_icon="🍳")
st.title("🍳 Recipe Generator")
st.caption("Tell me what's in your kitchen and I'll suggest a recipe.")

if not (os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")):
    st.error("No API key found. Add GEMINI_API_KEY to your .env file and restart the app.")
    st.stop()

ingredients_text = st.text_area(
    "Ingredients (comma-separated)",
    placeholder="tomatoes, potatoes, onions, salt, black pepper",
)

col1, col2 = st.columns(2)
cuisine = col1.selectbox("Cuisine", CUISINES)
diet = col2.selectbox("Diet", DIETS)
max_words = st.slider("Max recipe length (words)", 50, 300, 100, step=25)

if st.button("Generate recipe", type="primary"):
    ingredients = [i.strip() for i in ingredients_text.split(",") if i.strip()]
    if not ingredients:
        st.warning("Please enter at least one ingredient.")
    else:
        try:
            with st.spinner("Cooking something up..."):
                recipe = generate_recipe(ingredients, cuisine, diet, max_words)
            st.session_state.setdefault("history", []).insert(0, recipe)
            st.markdown(recipe)
            st.download_button("Download recipe", recipe, file_name="recipe.md")
        except Exception as e:
            st.error(f"Something went wrong: {e}")

history = st.session_state.get("history", [])
if len(history) > 1:
    with st.expander("Previous recipes"):
        for r in history[1:]:
            st.markdown(r)
            st.divider()
