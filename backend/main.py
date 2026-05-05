from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import IntegrityError
from database import SessionLocal, engine
import models, schemas

import os

app = FastAPI(title="Gestión de Automóviles")

# CORS — acepta el frontend en dev (5173) y en producción Docker (80)
_origins_env = os.getenv("CORS_ORIGINS", "")
_extra = [o.strip() for o in _origins_env.split(",") if o.strip()]
_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost",
    "http://localhost:80",
    "http://127.0.0.1",
    "http://127.0.0.1:80",
] + _extra

app.add_middleware(
    CORSMiddleware,
    allow_origins=_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Crea las tablas si aún no existen
models.Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def load_auto(db: Session):
    return db.query(models.Auto).options(
        joinedload(models.Auto.marca),
        joinedload(models.Auto.carroceria),
        joinedload(models.Auto.combustible),
        joinedload(models.Auto.motor),
        joinedload(models.Auto.riesgo),
        joinedload(models.Auto.perdida),
    )


# ── Catálogos ──────────────────────────────────────────────────────────────────

@app.get("/marcas", response_model=list[schemas.MarcaRead])
def get_marcas(db: Session = Depends(get_db)):
    return db.query(models.Marca).order_by(models.Marca.nombre).all()

@app.get("/carrocerias", response_model=list[schemas.CarroceriaRead])
def get_carrocerias(db: Session = Depends(get_db)):
    return db.query(models.Carroceria).order_by(models.Carroceria.tipo).all()

@app.get("/combustibles", response_model=list[schemas.CombustibleRead])
def get_combustibles(db: Session = Depends(get_db)):
    return db.query(models.Combustible).order_by(models.Combustible.tipo).all()

@app.get("/motores", response_model=list[schemas.MotorRead])
def get_motores(db: Session = Depends(get_db)):
    return db.query(models.Motor).all()

@app.get("/riesgos", response_model=list[schemas.RiesgoRead])
def get_riesgos(db: Session = Depends(get_db)):
    return db.query(models.Riesgo).order_by(models.Riesgo.nivel).all()

@app.get("/perdidas", response_model=list[schemas.PerdidaRead])
def get_perdidas(db: Session = Depends(get_db)):
    return db.query(models.Perdida).all()


# ── CRUD Autos ─────────────────────────────────────────────────────────────────

@app.get("/autos", response_model=list[schemas.AutoResponse])
def get_autos(db: Session = Depends(get_db)):
    return load_auto(db).all()

@app.get("/autos/{id_auto}", response_model=schemas.AutoResponse)
def get_auto(id_auto: int, db: Session = Depends(get_db)):
    auto = load_auto(db).filter(models.Auto.id_auto == id_auto).first()
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    return auto

@app.post("/autos", response_model=schemas.AutoResponse, status_code=201)
def create_auto(data: schemas.AutoCreate, db: Session = Depends(get_db)):
    auto = models.Auto(**data.model_dump())
    db.add(auto)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"El número de serie '{data.numero_motor_serie}' ya está registrado")
    db.refresh(auto)
    return load_auto(db).filter(models.Auto.id_auto == auto.id_auto).first()

@app.put("/autos/{id_auto}", response_model=schemas.AutoResponse)
def update_auto(id_auto: int, data: schemas.AutoUpdate, db: Session = Depends(get_db)):
    auto = db.query(models.Auto).filter(models.Auto.id_auto == id_auto).first()
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(auto, field, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"El número de serie '{data.numero_motor_serie}' ya está en uso por otro vehículo")
    db.refresh(auto)
    return load_auto(db).filter(models.Auto.id_auto == auto.id_auto).first()

@app.delete("/autos/{id_auto}", status_code=204)
def delete_auto(id_auto: int, db: Session = Depends(get_db)):
    auto = db.query(models.Auto).filter(models.Auto.id_auto == id_auto).first()
    if not auto:
        raise HTTPException(status_code=404, detail="Auto no encontrado")
    db.delete(auto)
    db.commit()
