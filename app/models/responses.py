from abc import ABC
from pydantic import BaseModel


class Responses(ABC, BaseModel):
    success : bool = True
    error: str | None = None 


class ApiResponse(Responses):
    pass    


class DBResponse(Responses):
    data: list | None = None