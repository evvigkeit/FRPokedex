from abc import ABC
from pydantic import BaseModel
from typing import Any


class Responses(ABC, BaseModel):
    success : bool = True
    error: str | None = None 


class ApiResponse(Responses):
    pass    


class DBResponse(Responses):
    data: Any 