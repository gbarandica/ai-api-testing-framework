"""Contrato para el recurso de publicaciones del laboratorio."""

from pydantic import BaseModel, ConfigDict, Field


class Post(BaseModel):
    model_config = ConfigDict(strict=True, extra="ignore")

    user_id: int = Field(alias="userId")
    id: int
    title: str
    body: str
