from pydantic import BaseModel

class CourseCreate(BaseModel):
    title: str
    description: str

class CourseUpdate(BaseModel):
    title: str | None = None
    description: str | None = None

class CourseOut(BaseModel):
    id: int
    title: str
    description: str
    is_published: bool

    class Config:
        from_attributes = True

