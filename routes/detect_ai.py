from flask import Flask, request, jsonify
import fitz  # PyMuPDF
import io

app = Flask(__name__)

def read_pdf(file_storage):
    """Convertir le fichier PDF uploadé en texte brut."""
    text = ""
    try:
        with fitz.open(stream=file_storage.read(), filetype="pdf") as pdf:
            for page in pdf:
                text += page.get_text()
    except Exception as e:
        print("Erreur lecture PDF :", e)
    return text

def simple_ai_score(text):
    """Simule la détection IA (tu peux remplacer par ton vrai modèle plus tard)."""
    avg_word_len = sum(len(w) for w in text.split()) / max(len(text.split()), 1)
    uniq_ratio = len(set(text.split())) / max(len(text.split()), 1)
    ai_prob = round(min(1.0, abs(0.5 * avg_word_len + 0.5 * (1 - uniq_ratio))), 2)
    reason = f"avg_word_len={avg_word_len:.2f}, uniq_ratio={uniq_ratio:.2f}"
    return {"ai_prob": ai_prob, "reason": reason}

@app.route('/detect_ai', methods=['POST'])
def detect_ai():
    text = ""
    if 'file' in request.files:
        file = request.files['file']
        if file and file.filename.endswith('.pdf'):
            text = read_pdf(file)
    elif 'text' in request.form:
        text = request.form.get('text', '')

    if not text.strip():
        return jsonify({"error": "Aucun texte fourni"}), 400

    res = simple_ai_score(text)
    return jsonify(res)

if __name__ == '__main__':
    app.run(debug=True)
