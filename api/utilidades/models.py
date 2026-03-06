#importamos desde fastAPI, la clases FastAPI y Response
from typing import Union
from enum import Enum
from pydantic import BaseModel, Field


class SO(str, Enum):
    windows = "windows"
    mac = "mac"
    chrome = "chrome"

# Modelo para un Laptop
class Portatil(BaseModel):
    modelo: str
    precio : int = 0
    OS : SO | None = Field(default=None, description="Sistema operativo")
    marca: str = None
    pantallatactil: bool = None
