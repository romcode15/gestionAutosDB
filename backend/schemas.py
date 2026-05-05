from pydantic import BaseModel
from typing import Optional

# ── Catálogos ──────────────────────────────────────────────────────────────────

class MarcaRead(BaseModel):
    id_marca: int
    nombre: str
    class Config: from_attributes = True

class CarroceriaRead(BaseModel):
    id_carroceria: int
    tipo: str
    class Config: from_attributes = True

class CombustibleRead(BaseModel):
    id_combustible: int
    tipo: str
    class Config: from_attributes = True

class MotorRead(BaseModel):
    id_motor: int
    engine_type: Optional[str]
    num_cylinders: Optional[int]
    engine_size: Optional[int]
    class Config: from_attributes = True

class RiesgoRead(BaseModel):
    id_riesgo: int
    nivel: Optional[int]
    class Config: from_attributes = True

class PerdidaRead(BaseModel):
    id_perdida: int
    valor: Optional[float]
    class Config: from_attributes = True

# ── Auto ───────────────────────────────────────────────────────────────────────

class AutoResponse(BaseModel):
    id_auto: int
    numero_motor_serie: str
    price: Optional[float]
    horsepower: Optional[int]
    city_mpg: Optional[int]
    highway_mpg: Optional[int]
    num_doors: Optional[int]
    id_marca: Optional[int]
    id_carroceria: Optional[int]
    id_combustible: Optional[int]
    id_motor: Optional[int]
    id_riesgo: Optional[int]
    id_perdida: Optional[int]
    marca: Optional[MarcaRead]
    carroceria: Optional[CarroceriaRead]
    combustible: Optional[CombustibleRead]
    motor: Optional[MotorRead]
    riesgo: Optional[RiesgoRead]
    perdida: Optional[PerdidaRead]

    class Config:
        from_attributes = True

class AutoCreate(BaseModel):
    numero_motor_serie: str
    price: Optional[float] = None
    horsepower: Optional[int] = None
    city_mpg: Optional[int] = None
    highway_mpg: Optional[int] = None
    num_doors: Optional[int] = None
    id_marca: Optional[int] = None
    id_carroceria: Optional[int] = None
    id_combustible: Optional[int] = None
    id_motor: Optional[int] = None
    id_riesgo: Optional[int] = None
    id_perdida: Optional[int] = None

class AutoUpdate(BaseModel):
    numero_motor_serie: Optional[str] = None
    price: Optional[float] = None
    horsepower: Optional[int] = None
    city_mpg: Optional[int] = None
    highway_mpg: Optional[int] = None
    num_doors: Optional[int] = None
    id_marca: Optional[int] = None
    id_carroceria: Optional[int] = None
    id_combustible: Optional[int] = None
    id_motor: Optional[int] = None
    id_riesgo: Optional[int] = None
    id_perdida: Optional[int] = None
