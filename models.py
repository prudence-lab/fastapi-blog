from pydantic import BaseModel

# Used for response (includes id)
class Post(BaseModel):
    id: int
    title: str
    content: str
    published: bool = True

# Used for creating new posts (client doesn't provide id)
class PostCreate(BaseModel):
    title: str
    content: str
    published: bool = True