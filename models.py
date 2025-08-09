from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Entry(Base):
        __tablename__ = "entries"
        name = Column(String(50), primary_key = True)
        age = Column(Integer, nullable = True)
        title = Column (String(50), nullable = False)
        hometown = Column(String(100), nullable = True)
        createdAt = Column(DateTime, default=datetime.utcnow, primary_key = True)