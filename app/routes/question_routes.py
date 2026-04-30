from flask import Blueprint, request, jsonify
from app.services.question_service import create_questions, get_all_question_sets
from app.extensions import SessionLocal
from app.models.question_set import QuestionSet
from app.models.question import Question

question_bp = Blueprint("question", __name__)

@question_bp.route("/questions/generate", methods=["POST"])
def generate():
    data = request.get_json()
    
    subject = data.get("subject")
    topic = data.get("topic")
    difficulty = data.get("difficulty", "Sedang")
    num_questions = data.get("num_questions", 5)

    if not all([subject, topic]):
        return jsonify({"error": "Mata pelajaran dan topik harus diisi!"}), 400

    try:
        num_questions = int(num_questions)
        if num_questions < 1 or num_questions > 10:
            return jsonify({"error": "Jumlah soal harus antara 1 sampai 10"}), 400
            
        result = create_questions(subject, topic, difficulty, num_questions)
        return jsonify({"message": "Soal berhasil dibuat!", "data": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@question_bp.route("/questions", methods=["GET"])
def get_all():
    page = request.args.get("page", default=1, type=int)
    per_page = request.args.get("per_page", default=10, type=int)
    data = get_all_question_sets(page=page, per_page=per_page)
    return jsonify(data)

@question_bp.route("/questions/<int:id>", methods=["DELETE"])
def delete_question_set(id):
    session = SessionLocal()
    try:
        q_set = session.query(QuestionSet).filter(QuestionSet.id == id).first()
        if not q_set:
            return jsonify({"error": "Set soal tidak ditemukan"}), 404
        
        # Hapus semua soal yang terhubung ke Set ini
        session.query(Question).filter(Question.set_id == id).delete()
        # Hapus Set nya
        session.delete(q_set)
            
        session.commit()
        return jsonify({"message": "Set soal berhasil dihapus!"})
    except Exception as e:
        session.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        session.close()