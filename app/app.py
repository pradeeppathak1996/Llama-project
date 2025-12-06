from flask import Flask
from controllers.chat_controller import chat_bp
from models.chat_model import init_db

def create_app():
    app = Flask(__name__)
    app.register_blueprint(chat_bp)
    init_db()
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)