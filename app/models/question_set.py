from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone
from app.extensions import Base

class QuestionSet(Base):
    __tablename__ = "question_sets"

    id = Column(Integer, primary_key=True)
    subject = Column(String(100))       # Mata pelajaran
    topic = Column(String(200))         # Topik materi
    difficulty = Column(String(50))     # Tingkat kesulitan
    num_questions = Column(Integer)     # Jumlah soal yang diminta
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))