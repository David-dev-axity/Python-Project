from dataclasses import dataclass
from datetime import date
from pydantic import BaseModel, Field



@dataclass(order=True)
class User:
    id: int
    name: str
    birth_year: int
    active: bool = True

    @property
    def age(self) -> int:
        current_year = date.today().year
        return current_year - self.birth_year

    def deactivate(self) -> None:
        self.active = False

class UserIn(BaseModel):
    name: str = Field(min_length=2)
    birth_year: int = Field(gt=1900)


class UserOut(BaseModel):
    id: int
    name: str
    age: int
    active: bool


def create_user(user_id: int, data: UserIn) -> User:
    return User(
        id=user_id,
        name=data.name,
        birth_year=data.birth_year
    )


def to_user_out(user: User) -> UserOut:
    return UserOut(
        id=user.id,
        name=user.name,
        age=user.age,
        active=user.active
    )
    