from flask import Flask, send_from_directory
from flask_cors import CORS
from app.extensions import Base, engine

# Ganti import bio_bp menjadi question_bp
from app.routes.question_routes import question_bp

def create_app():
    app = Flask(__name__, static_folder="../static", static_url_path="")
    CORS(app)
    
    # Otomatis membuat tabel-tabel soal yang baru
    Base.metadata.create_all(bind=engine)
    
    # Daftarkan jalur API pertanyaan
    app.register_blueprint(question_bp)

    @app.route("/")
    def index():
        return send_from_directory(app.static_folder, "index.html")

    return app