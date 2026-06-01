# FAQ Chatbot Using NLP

## Project Overview

This project is an intelligent FAQ Chatbot developed using Python, Flask, NLTK, and Scikit-learn. The chatbot is designed to answer frequently asked questions by processing user input and finding the most relevant response using Natural Language Processing (NLP) techniques.

## Features

* Interactive web-based chatbot interface
* Natural Language Processing using NLTK
* Text preprocessing and tokenization
* Similarity-based response matching
* User-friendly design
* Fast and accurate FAQ retrieval

## Technologies Used

* Python
* Flask
* NLTK
* Scikit-learn
* HTML
* CSS
* JavaScript

## Project Structure

faq_chatbot/

├── app.py

├── requirements.txt

├── README.md

├── templates/

│   └── index.html

├── static/

│   ├── style.css

│   └── script.js

└── faq_data.json

## Installation

1. Clone the repository:

git clone https://github.com/srijacharini396-web/chatbot-for-FAQs.git

2. Navigate to the project directory:

cd chatbot-for-FAQs

3. Install dependencies:

python -m pip install -r requirements.txt

4. Download NLTK resources:

python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab')"

5. Run the application:

python app.py

6. Open your browser and visit:

http://127.0.0.1:5000

## How It Works

1. User enters a question.
2. The chatbot preprocesses the text using NLP techniques.
3. The system compares the query with stored FAQ questions.
4. The most relevant answer is returned to the user.

## Future Enhancements

* Voice-based interaction
* Database integration
* Multi-language support
* AI-powered response generation
* Deployment on cloud platforms

## Author

Srija Charini

## License

This project is created for educational and internship purposes.
