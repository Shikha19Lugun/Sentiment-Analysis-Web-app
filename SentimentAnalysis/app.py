import streamlit as st
import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt


# --- FUNCTION FOR ANALYSIS ---
def get_sentiment(text):
    lowercase = text.lower()
    cleaned_text = lowercase.translate(str.maketrans('', '', string.punctuation))
    score = SentimentIntensityAnalyzer().polarity_scores(cleaned_text)

    if score['neg'] > score['pos']:
        return "Negative Sentiment"
    elif score['neg'] < score['pos']:
        return "Positive Sentiment"
    else:
        return "Neutral Sentiment"


# --- STREAMLIT UI ---
st.title("Sentiment Analysis Web App")
user_input = st.text_area("Enter text to analyze:", height=150)

if st.button("Analyze Sentiment"):
    if user_input:
        # Get result
        result = get_sentiment(user_input)

        # 1. READ AND DISPLAY HTML
        with open("style.html", "r") as f:
            html_template = f.read()

        # Inject the result into the HTML
        render_html = html_template.replace("{{sentiment}}", result)
        st.markdown(render_html, unsafe_allow_html=True)

        # 2. GENERATE AND DISPLAY GRAPH (Optional)
        st.subheader("Sentiment Scores")
        score = SentimentIntensityAnalyzer().polarity_scores(user_input)
        fig, ax = plt.subplots()
        ax.bar(['Negative', 'Neutral', 'Positive'], [score['neg'], score['neu'], score['pos']],
               color=['red', 'gray', 'green'])
        st.pyplot(fig)
    else:
        st.error("Please enter some text first!")
