from sqlalchemy import Column, Integer, String, ForeignKey, Text
from app.db.base import Base

class Module(Base):
    __tablename__ = "modules"

    id = Column(Integer, primary_key=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)

    title = Column(String, nullable=False)
    content_type = Column(String, nullable=False)  # "video" | "text"
    content = Column(Text, nullable=False)         # URL or text
    order = Column(Integer, nullable=False)
