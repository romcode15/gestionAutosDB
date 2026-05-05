from sqlalchemy import Column, Integer, ForeignKey, Float, String, BigInteger, UniqueConstraint
from sqlalchemy.orm import relationship
from database import Base

class Marca(Base):
    __tablename__ = "marca"
    id_marca = Column(Integer, primary_key=True)
    nombre = Column(String(100))
    autos = relationship("Auto", back_populates="marca")

class Carroceria(Base):
    __tablename__ = "carroceria"
    id_carroceria = Column(Integer, primary_key=True)
    tipo = Column(String(100))
    autos = relationship("Auto", back_populates="carroceria")

class Combustible(Base):
    __tablename__ = "combustible"
    id_combustible = Column(Integer, primary_key=True)
    tipo = Column(String(100))
    autos = relationship("Auto", back_populates="combustible")

class Motor(Base):
    __tablename__ = "motor"
    id_motor = Column(Integer, primary_key=True)
    engine_type = Column(String(100))
    num_cylinders = Column(Integer)
    engine_size = Column(Integer)
    autos = relationship("Auto", back_populates="motor")

class Riesgo(Base):
    __tablename__ = "riesgo"
    id_riesgo = Column(Integer, primary_key=True)
    nivel = Column(Integer)
    autos = relationship("Auto", back_populates="riesgo")

class Perdida(Base):
    __tablename__ = "perdida"
    id_perdida = Column(Integer, primary_key=True)
    valor = Column(Float)
    autos = relationship("Auto", back_populates="perdida")

class Auto(Base):
    __tablename__ = "auto"
    id_auto = Column(BigInteger, primary_key=True, autoincrement=True)
    numero_motor_serie = Column(String(50), nullable=False, unique=True)
    price = Column(Float)
    horsepower = Column(Integer)
    city_mpg = Column(Integer)
    highway_mpg = Column(Integer)
    num_doors = Column(Integer)
    
    # Foreign Keys
    id_marca = Column(Integer, ForeignKey("marca.id_marca"))
    id_combustible = Column(Integer, ForeignKey("combustible.id_combustible"))
    id_motor = Column(Integer, ForeignKey("motor.id_motor"))
    id_carroceria = Column(Integer, ForeignKey("carroceria.id_carroceria"))
    id_riesgo = Column(Integer, ForeignKey("riesgo.id_riesgo"))
    id_perdida = Column(Integer, ForeignKey("perdida.id_perdida"))

    # Relaciones para acceder a los nombres en lugar de IDs
    marca = relationship("Marca", back_populates="autos")
    carroceria = relationship("Carroceria", back_populates="autos")
    combustible = relationship("Combustible", back_populates="autos")
    motor = relationship("Motor", back_populates="autos")
    riesgo = relationship("Riesgo", back_populates="autos")
    perdida = relationship("Perdida", back_populates="autos")