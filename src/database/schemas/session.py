from pydantic import BaseModel, ConfigDict



class SessionCreate(BaseModel):
    user_id: int
    token: str


class SessionRead(BaseModel):
    id: int
    user_id: int
    token: str

    model_config = ConfigDict(from_attributes=True)