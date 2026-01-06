from pydantic import BaseModel

class SaveResponse(BaseModel):
    message: str
    saved: bool
