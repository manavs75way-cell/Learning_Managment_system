from sqlalchemy import Column, Integer, ForeignKey, Boolean, UniqueConstraint
from app.db.base import Base

class Progress(Base):
    __tablename__ = "progress"

    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    module_id = Column(Integer, ForeignKey("modules.id"), nullable=False)
    completed = Column(Boolean, default=False)

    __table_args__ = (
        UniqueConstraint("student_id", "module_id", name="uq_student_module"),
    )
