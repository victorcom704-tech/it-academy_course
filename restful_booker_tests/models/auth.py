from pydantic import BaseModel, Field


class GetTokenRequest(BaseModel):
    username: str
    password: str


class GetTokenResponse(BaseModel):
    token: str = Field(min_length=1, max_length=64)
