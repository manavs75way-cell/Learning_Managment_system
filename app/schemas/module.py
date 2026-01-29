from pydantic import BaseModel

class ModuleCreate(BaseModel):
    title: str
    content_type: str  # "video" | "text"
    content: str       # URL or text
    order: int

class ModuleOut(BaseModel):
    id: int
    course_id: int
    title: str
    content_type: str
    content: str
    order: int

    class Config:
        from_attributes = True
