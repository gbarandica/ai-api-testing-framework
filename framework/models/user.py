"""Contratos para el recurso de usuarios del laboratorio."""

from pydantic import BaseModel, ConfigDict, Field


class Geo(BaseModel):
    model_config = ConfigDict(strict=True, extra="ignore")

    lat: str
    lng: str


class Address(BaseModel):
    model_config = ConfigDict(strict=True, extra="ignore")

    street: str
    suite: str
    city: str
    zipcode: str
    geo: Geo


class Company(BaseModel):
    model_config = ConfigDict(strict=True, extra="ignore")

    name: str
    catch_phrase: str = Field(alias="catchPhrase")
    bs: str


class User(BaseModel):
    model_config = ConfigDict(strict=True, extra="ignore")

    id: int
    name: str
    username: str
    email: str
    address: Address
    phone: str
    website: str
    company: Company
