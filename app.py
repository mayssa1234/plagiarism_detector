from flask import Flask, request, jsonify, render_template
import os
import fitz  # PyMuPDF
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

app = Flask(__name__)

# Dossier des articles de référence
REFERENCE_FOLDER = "uploads/reference"

# --- Fonction pour extraire le texte d'un PDF ---
def extract_text_from_pdf(pdf_file):
    text = ""
    try:
        with fitz.open(pdf_file) as doc:
            for page in doc:
                text += page.get_text()
    except Exception as e:
        print("Erreur lecture PDF :", e)
    return text.strip()

# --- Charger tous les textes de référence ---
def load_reference_texts():
    reference_texts = []
    for filename in os.listdir(REFERENCE_FOLDER):
        if filename.endswith(".pdf"):
            path = os.path.join(REFERENCE_FOLDER, filename)
            text = extract_text_from_pdf(path)
            reference_texts.append(text)
    print(f"{len(reference_texts)} articles de référence chargés.")
    return reference_texts

# --- Détection IA simple (heuristique linguistique) ---
def detect_ai_text(text):
    words = re.findall(r'\w+', text.lower())
    if not words:
        return {"ai_prob": 0.0, "reason": "Texte vide"}

    avg_word_len = sum(len(w) for w in words) / len(words)
    uniq_ratio = len(set(words)) / len(words)

    ai_prob = (avg_word_len / 6.5) * (1 - uniq_ratio)
    ai_prob = round(max(0.0, min(ai_prob, 1.0)), 2)

    reason = f"avg_word_len={avg_word_len:.2f}, uniq_ratio={uniq_ratio:.2f}"
    return {"ai_prob": ai_prob, "reason": reason}

# --- Page principale ---
@app.route('/')
def index():
    return render_template('index.html')

# --- Route combinée pour IA et plagiat ---
@app.route('/analyze', methods=['POST'])
def analyze():
    test_text = request.form.get('text', '').strip()
    test_pdf = request.files.get('file')

    # Si PDF fourni, extraire le texte
    if test_pdf and test_pdf.filename:
        test_text += "\n" + extract_text_from_pdf(test_pdf)

    if not test_text:
        return jsonify({"error": "Aucun texte fourni"}), 400

    # Détection IA
    ai_result = detect_ai_text(test_text)

    # Plagiat
    reference_texts = load_reference_texts()
    if not reference_texts:
        return jsonify({"error": "Aucune base de référence"}), 400

    vectorizer = TfidfVectorizer().fit_transform([test_text] + reference_texts)
    vectors = vectorizer.toarray()
    cosine_similarities = cosine_similarity([vectors[0]], vectors[1:])[0]
    plagiarism_rate = round(float(max(cosine_similarities)) * 100, 2)
    most_similar_idx = int(cosine_similarities.argmax())

    return jsonify({
        "ai_prob": ai_result["ai_prob"],
        "reason": ai_result["reason"],
        "plagiarism_rate": plagiarism_rate,
        "most_similar_idx": most_similar_idx
    })

if __name__ == '__main__':
    app.run(debug=True)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         