
from pydantic import BaseModel, Field


class StudentInput(BaseModel):
    studytime: int = Field(ge=1, le=4)
    failures: int = Field(ge=0, le=4)
    absences: int = Field(ge=0)
    G1: int = Field(ge=0, le=20)
    G2: int = Field(ge=0, le=20)