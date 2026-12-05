# Recipe Generator App

A Streamlit web app that uses a generative AI model (LLM) to suggest recipes from the ingredients you have. Enter your ingredients, pick a cuisine and diet, set a maximum recipe length, and get a recipe with an ingredient list and step-by-step instructions that you can download.

## Demo

**Home screen**

![Home](docs/screenshot-home.png)

**Enter ingredients and choose cuisine, diet and recipe length**

![Input](docs/screenshot-input.png)

**Generated recipe with a download button**

![Result](docs/screenshot-result.png)

## Features

- Free-text ingredient input (comma-separated)
- **Cuisine** and **Diet** selectors (for example Chinese, Vegetarian, or Any)
- **Max recipe length** slider (in words)
- Generates a recipe with a title, ingredients and instructions
- **Download recipe** button to save the result

## How it works

1. You type the ingredients you have and choose your preferences.
2. The app builds a prompt from your ingredients, cuisine, diet and length preference.
3. The prompt is sent to a large language model, which writes the recipe.
4. The recipe is shown in the app and can be downloaded.

## Tech stack

- Python
- Streamlit
- Generative AI / Large Language Model (LLM) API
- Prompt engineering

## Run locally

**1. Clone the repo and install dependencies**
```bash
git clone https://github.com/Ana11117/recipe-generator-app.git
cd recipe-generator-app
pip install -r requirements.txt
```

**2. Add your API key**

Copy `.env.example` to `.env` and put your own key in it. Never commit your real `.env` file.
```bash
copy .env.example .env      # Windows
# cp .env.example .env      # Mac / Linux
```

**3. Start the app**
```bash
streamlit run app.py
```
Then open http://localhost:8501.

## Limitations

- Recipes are written by an LLM, so quantities, cooking times and nutrition are not guaranteed to be accurate.
- Check ingredients yourself if you have allergies or strict dietary needs, because the diet option is a request to the model and not a guarantee.
- Output quality depends on the ingredients you enter.

## Possible improvements

- Add serving size and cooking time options
- Show nutrition estimates
- Save favorite recipes
- Support ingredient photos as input

## Author

**Almas Banu D** | [GitHub](https://github.com/Ana11117) | [LinkedIn](https://linkedin.com/in/almas-banu-d-33417a395)
