from optparse import Option
from typing import Optional

from pydantic import BaseModel
from pydantic.fields import Field


class Address(BaseModel):
    country: str
    city: str
    street: str
    flat_house: str


class CreditCard(BaseModel):
    num: str
    cvv: str
    exp_date: str


class UserCreate(BaseModel):
    name: str
    surname: str
    email: str
    phone: Optional[str] = None
    date_of_birth: Optional[str] = None
    address: Optional[Address] = None
    gender: Optional[str] = None
    company: Optional[str] = None
    salary: Optional[float] = None
    about_me: str
    credit_card: Optional[CreditCard] = None


class UserUpdate(BaseModel):
    name: Optional[str] = None
    surname: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    date_of_birth: Optional[str] = None
    address: Optional[Address] = None
    gender: Optional[str] = None
    company: Optional[str] = None
    salary: Optional[float] = None
    credit_card: Optional[CreditCard] = None


class UserUpdateRequest(BaseModel):
    id: int = Field(description="User ID that should be updated.")
    new_info: Optional[UserUpdate] = None


class UserRequest(BaseModel):
    id: int = Field(description="The ID of the user")


class SearchUserRequest(BaseModel):
    name: str = Field(description="Search by user name")
    surname: str = Field(description="Search by user surname")
    email: str = Field(description="Search by user email")
    gender: str = Field(description="Search by user gender")
