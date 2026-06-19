from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from database import base

class Todo(base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, index=True)
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
   

