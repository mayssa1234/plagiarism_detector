from flask import Blueprint, request, jsonify
import difflib

check_bp = Blueprint('check', __name__)

@check_bp.route('/check', methods=['POST'])
def check():
    user_text = request.form.get('user_text', '')
    corpus_text = request.form.get('corpus_text', '')
    
    similarity = difflib.SequenceMatcher(None, user_text, corpus_text).ratio()
    return jsonify({
        "plagiarism_rate": similarity,
        "hits": []
    })
