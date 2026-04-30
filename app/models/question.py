from sqlalchemy import Column, Integer, Text, String, DateTime, ForeignKey
from datetime import datetime, timezone
from app.extensions import Base

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True)
    question_text = Column(Text)        # Teks soal
    options = Column(Text)              # Pilihan ganda (A, B, C, D) disimpan sebagai teks JSON
    answer = Column(String(10))         # Kunci Jawaban
    set_id = Column(Integer, ForeignKey("question_sets.id")) # Terhubung ke set soal
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))