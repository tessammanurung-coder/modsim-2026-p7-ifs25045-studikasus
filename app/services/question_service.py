import json
from app.extensions import SessionLocal
from app.models.question_set import QuestionSet
from app.models.question import Question
from app.services.llm_service import generate_from_llm
from app.utils.parser import parse_llm_response

def create_questions(subject: str, topic: str, difficulty: str, num_questions: int):
    session = SessionLocal()
    try:
        # Memberi peran AI sebagai Guru Pembuat Soal
        prompt = f"""
        Kamu adalah seorang guru dan pembuat soal ujian yang ahli.
        Tugasmu adalah membuat {num_questions} soal pilihan ganda berdasarkan:
        - Mata Pelajaran: {subject}
        - Topik: {topic}
        - Tingkat Kesulitan: {difficulty}

        Setiap soal harus memiliki 4 pilihan (A, B, C, D) dan cantumkan Kunci Jawabannya.
        
        Wajib kembalikan HANYA dalam format JSON persis seperti ini, tanpa teks tambahan apapun:
        {{
            "questions":[
                {{
                    "question_text": "Teks pertanyaan di sini...",
                    "options":["A. Pilihan 1", "B. Pilihan 2", "C. Pilihan 3", "D. Pilihan 4"],
                    "answer": "A"
                }}
            ]
        }}
        """

        # 1. Panggil AI
        result = generate_from_llm(prompt)
        data = parse_llm_response(result)
        questions_data = data.get("questions",[])

        # 2. Simpan input (Set Soal) ke database
        q_set = QuestionSet(
            subject=subject, 
            topic=topic, 
            difficulty=difficulty, 
            num_questions=len(questions_data)
        )
        session.add(q_set)
        session.commit()

        # 3. Simpan setiap soal (Output) ke database
        saved_questions =[]
        for q in questions_data:
            # Kita menggunakan json.dumps untuk mengubah list (array) menjadi teks agar bisa disimpan di SQLite
            q_options = q.get("options",[])
            question_entry = Question(
                question_text=q.get("question_text"),
                options=json.dumps(q_options),
                answer=q.get("answer"),
                set_id=q_set.id
            )
            session.add(question_entry)
            
            # Format untuk dikembalikan ke Frontend
            saved_questions.append({
                "question_text": question_entry.question_text,
                "options": q_options,
                "answer": question_entry.answer
            })
            
        session.commit()
        return saved_questions

    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()

def get_all_question_sets(page: int = 1, per_page: int = 10):
    session = SessionLocal()
    try:
        query = session.query(QuestionSet).order_by(QuestionSet.id.desc())
        total = query.count()
        sets = query.offset((page - 1) * per_page).limit(per_page).all()
        
        result =[]
        for s in sets:
            # Ambil 1 soal pertama sebagai "Preview" di tabel Riwayat
            first_q = session.query(Question).filter(Question.set_id == s.id).first()
            preview = first_q.question_text if first_q else "Tidak ada soal"
            
            result.append({
                "id": s.id,
                "subject": s.subject,
                "topic": s.topic,
                "difficulty": s.difficulty,
                "num_questions": s.num_questions,
                "preview": preview,
                "created_at": s.created_at.isoformat()
            })
            
        return {
            "page": page,
            "per_page": per_page,
            "total": total,
            "total_pages": (total + per_page - 1) // per_page,
            "data": result
        }
    finally:
        session.close()