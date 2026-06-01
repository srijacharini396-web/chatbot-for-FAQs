from flask import Flask, render_template, request, jsonify
import json
import nltk
from nltk.tokenize import word_tokenize
import string

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Text preprocessing function
def preprocess_text(text):

    # Convert to lowercase
    text = text.lower()

    # Tokenization
    tokens = word_tokenize(text)

    # Remove punctuation
    tokens = [
        word for word in tokens
        if word not in string.punctuation
    ]

    # Join words back
    return " ".join(tokens)

# Load FAQ data
with open("faqs.json", "r") as file:
    faqs = json.load(file)

# Extract and preprocess questions
questions = [
    preprocess_text(faq["question"])
    for faq in faqs
]

answers = [faq["answer"] for faq in faqs]

# Vectorize questions
vectorizer = TfidfVectorizer(stop_words='english')
question_vectors = vectorizer.fit_transform(questions)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_answer", methods=["POST"])
def get_answer():

    user_input = request.json["question"]

    # Greeting responses
    greetings = [
        "hello",
        "hi",
        "hey",
        "good morning",
        "good evening"
    ]

    if user_input.lower() in greetings:
        return jsonify({
            "answer": "Hello! How can I help you today?"
        })

    # Preprocess user input
    processed_input = preprocess_text(user_input)

    # Convert into vector
    user_vector = vectorizer.transform([processed_input])

    # Calculate similarity
    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    # Best matching FAQ
    best_match_index = similarity.argmax()
    best_score = similarity[0][best_match_index]

    # Response
    if best_score > 0.1:
        answer = answers[best_match_index]
    else:
        answer = "Sorry, I couldn't understand your question."

    return jsonify({
        "answer": answer
    })

if __name__ == "__main__":
    app.run(debug=True)