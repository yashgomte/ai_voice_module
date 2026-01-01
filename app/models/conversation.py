from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from app.core.database import Base


class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    raw_text = Column(Text, nullable=False)
    normalized_english = Column(Text, nullable=False)
    intent = Column(String(50), nullable=False)
    reply_english = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
