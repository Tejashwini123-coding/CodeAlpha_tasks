from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

faqs = {
    "What is HTML?": "HTML is used to create web pages.",
    "What is CSS?": "CSS is used for styling web pages.",
    "What is JavaScript?": "JavaScript adds interactivity to websites.",
    "What is Python?": "Python is a programming language.",
    "What is AI?": "AI enables machines to perform tasks that normally require human intelligence.",
    "What is NLP?": "NLP helps computers understand human language.",
    "What is Flask?": "Flask is a lightweight python web framework."
}

questions = list(faqs.keys())

vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(questions)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_question = request.form['question']

    user_vector = vectorizer.transform([user_question])

    similarity = cosine_similarity(user_vector, faq_vectors)

    best_match = similarity.argmax()

    score = similarity[0][best_match]

    if score < 0.3:
         answer = "Sorry, I don't understand that question."
    else:
         answer = faqs[questions[best_match]]
    return jsonify({"answer": answer})

if __name__ == '__main__':
    app.run(debug=True)