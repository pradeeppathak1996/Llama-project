from flask import Blueprint, request, jsonify
from models.chat_model import save_chat, get_history
from services.llama_service import query_llama

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/ask", methods=["POST"])
def ask():
    user_input = request.json.get("question")
    if not user_input:
        return jsonify({"error": "No question provided"}), 400
    
    bot_response = query_llama(user_input)
    save_chat(user_input, bot_response)
    return jsonify({"answer": bot_response})

@chat_bp.route("/history", methods=["GET"])
def history():
    rows = get_history()
    return jsonify(rows)