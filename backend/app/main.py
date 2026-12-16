from __future__ import annotations

import hashlib
import hmac
import os
import secrets
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from typing import Annotated, Literal

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError
from fastapi import Depends, FastAPI, Header, HTTPException, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Numeric, String, Text, UniqueConstraint, create_engine, select
from sqlalchemy import event
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, sessionmaker


ROOT = Path(__file__).resolve().parents[1]
DATABASE_URL = os.getenv("CASANOVA_DATABASE_URL", f"sqlite:///{ROOT / 'casanova.db'}")
SESSION_COOKIE = "casanova_session"
SESSION_TTL = timedelta(minutes=30)
COOKIE_SECURE = os.getenv("CASANOVA_HTTPS", "").lower() in {"1", "true", "yes"}
FRONTEND_ORIGIN = os.getenv("CASANOVA_FRONTEND_ORIGIN", "http://localhost:5173")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {})
if DATABASE_URL.startswith("sqlite"):
    @event.listens_for(engine, "connect")
    def enable_sqlite_foreign_keys(dbapi_connection, _connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)
password_hasher = PasswordHasher()


class Base(DeclarativeBase):
    pass


class Building(Base):
    __tablename__ = "buildings"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    address: Mapped[str] = mapped_column(String(300), nullable=False)
    latitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    longitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    apartments: Mapped[list[Apartment]] = relationship(back_populates="building", cascade="", passive_deletes=True)


class Apartment(Base):
    __tablename__ = "apartments"
    __table_args__ = (UniqueConstraint("building_id", "number", name="uq_apartment_number_per_building"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    building_id: Mapped[int] = mapped_column(ForeignKey("buildings.id", ondelete="RESTRICT"), nullable=False, index=True)
    number: Mapped[str] = mapped_column(String(40), nullable=False)
    floor: Mapped[int] = mapped_column(Integer, nullable=False)
    area: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    bedrooms: Mapped[int] = mapped_column(Integer, nullable=False)
    bathrooms: Mapped[int] = mapped_column(Integer, nullable=False)
    price: Mapped[Decimal] = mapped_column(Numeric(14, 2), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    state: Mapped[str] = mapped_column(String(20), nullable=False)
    building: Mapped[Building] = relationship(back_populates="apartments")


class AdminSession(Base):
    __tablename__ = "admin_sessions"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    csrf_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)


Base.metadata.create_all(engine)


class BuildingInput(BaseModel):
    name: str = Field(min_length=1, max_length=160)
    address: str = Field(min_length=1, max_length=300)
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)

    @field_validator("name", "address")
    @classmethod
    def required_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("El campo es obligatorio")
        return value.strip()


class ApartmentInput(BaseModel):
    building_id: int = Field(gt=0)
    number: str = Field(min_length=1, max_length=40)
    floor: int = Field(ge=0)
    area: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    bedrooms: int = Field(ge=0)
    bathrooms: int = Field(ge=0)
    price: Decimal = Field(gt=0, max_digits=14, decimal_places=2)
    description: str = Field(min_length=1)
    state: Literal["Disponible", "Vendido"]

    @field_validator("number", "description")
    @classmethod
    def apartment_text_required(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("El campo es obligatorio")
        return value.strip()


class BuildingOut(BuildingInput):
    model_config = ConfigDict(from_attributes=True)
    id: int


class ApartmentOut(ApartmentInput):
    model_config = ConfigDict(from_attributes=True)
    id: int


app = FastAPI(title="CasaNova API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=[FRONTEND_ORIGIN], allow_credentials=True, allow_methods=["GET", "POST", "PUT", "DELETE"], allow_headers=["Content-Type", "X-CSRF-Token"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


Db = Annotated[Session, Depends(get_db)]


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _aware(dt: datetime) -> datetime:
    return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt


def current_session(request: Request, db: Db) -> AdminSession:
    sid = request.cookies.get(SESSION_COOKIE)
    if not sid or len(sid) != 64:
        raise HTTPException(401, "Se requiere una sesión administrativa")
    record = db.get(AdminSession, sid)
    now = utc_now()
    if record is None or record.revoked or _aware(record.expires_at) <= now:
        raise HTTPException(401, "La sesión no es válida o expiró")
    return record


def require_admin(record: Annotated[AdminSession, Depends(current_session)]) -> AdminSession:
    return record


def csrf_guard(request: Request, record: Annotated[AdminSession, Depends(require_admin)], csrf: Annotated[str | None, Header(alias="X-CSRF-Token")] = None) -> AdminSession:
    if request.headers.get("origin") != FRONTEND_ORIGIN:
        raise HTTPException(403, "Origen de solicitud no permitido")
    if not csrf:
        raise HTTPException(403, "Token CSRF requerido")
    digest = hashlib.sha256(csrf.encode()).hexdigest()
    if not hmac.compare_digest(digest, record.csrf_hash):
        raise HTTPException(403, "Token CSRF inválido")
    return record


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/auth/login")
def login(payload: dict, request: Request, response: Response, db: Db):
    if request.headers.get("origin") != FRONTEND_ORIGIN:
        raise HTTPException(403, "Origen de solicitud no permitido")
    encoded = os.getenv("ADMIN_PASSWORD_HASH")
    if not encoded:
        raise HTTPException(503, "La administración no está configurada")
    if not encoded.startswith("$argon2id$"):
        raise HTTPException(503, "Configuración de autenticación inválida")
    try:
        valid = password_hasher.verify(encoded, str(payload.get("password", "")))
    except VerifyMismatchError:
        raise HTTPException(401, "Credenciales inválidas") from None
    except (InvalidHashError, VerificationError):
        # Do not expose hash or parser details.
        raise HTTPException(503, "Configuración de autenticación inválida") from None
    except Exception:
        raise HTTPException(503, "Configuración de autenticación inválida") from None
    if not valid:
        raise HTTPException(401, "Credenciales inválidas")
    # Rotate existing sessions on successful authentication; never reuse a client supplied ID.
    for old in db.scalars(select(AdminSession).where(AdminSession.revoked.is_(False))).all():
        old.revoked = True
    sid = secrets.token_urlsafe(48)
    csrf = secrets.token_urlsafe(32)
    now = utc_now()
    db.add(AdminSession(id=sid, csrf_hash=hashlib.sha256(csrf.encode()).hexdigest(), created_at=now, expires_at=now + SESSION_TTL, revoked=False))
    db.commit()
    response.set_cookie(SESSION_COOKIE, sid, httponly=True, samesite="strict", secure=COOKIE_SECURE, max_age=int(SESSION_TTL.total_seconds()), path="/")
    response.headers["Cache-Control"] = "no-store"
    return {"authenticated": True, "csrf_token": csrf, "expires_in": 1800}


@app.get("/api/auth/session")
def session_info(record: Annotated[AdminSession, Depends(require_admin)]):
    remaining = max(0, int((_aware(record.expires_at) - utc_now()).total_seconds()))
    return {"authenticated": True, "expires_in": remaining}


@app.get("/api/auth/csrf")
def csrf_token(record: Annotated[AdminSession, Depends(require_admin)], response: Response, db: Db):
    token = secrets.token_urlsafe(32)
    record.csrf_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
    db.commit()
    response.headers["Cache-Control"] = "no-store"
    return {"csrf_token": token}


@app.post("/api/auth/logout")
def logout(response: Response, db: Db, record: Annotated[AdminSession, Depends(require_admin)], _csrf: Annotated[AdminSession, Depends(csrf_guard)]):
    record.revoked = True
    db.commit()
    response.delete_cookie(SESSION_COOKIE, path="/", httponly=True, samesite="strict", secure=COOKIE_SECURE)
    response.headers["Cache-Control"] = "no-store"
    return {"authenticated": False}


@app.get("/api/buildings", response_model=list[BuildingOut])
def list_buildings(db: Db):
    return db.scalars(select(Building).order_by(Building.name)).all()


@app.post("/api/buildings", response_model=BuildingOut, status_code=201)
def create_building(data: BuildingInput, db: Db, _auth: Annotated[AdminSession, Depends(csrf_guard)]):
    row = Building(**data.model_dump())
    db.add(row); db.commit(); db.refresh(row)
    return row


@app.get("/api/buildings/{building_id}", response_model=BuildingOut)
def get_building(building_id: int, db: Db):
    row = db.get(Building, building_id)
    if not row: raise HTTPException(404, "Edificio no encontrado")
    return row


@app.put("/api/buildings/{building_id}", response_model=BuildingOut)
def update_building(building_id: int, data: BuildingInput, db: Db, _auth: Annotated[AdminSession, Depends(csrf_guard)]):
    row = db.get(Building, building_id)
    if not row: raise HTTPException(404, "Edificio no encontrado")
    for key, value in data.model_dump().items(): setattr(row, key, value)
    db.commit(); db.refresh(row)
    return row


@app.delete("/api/buildings/{building_id}", status_code=204)
def delete_building(building_id: int, db: Db, _auth: Annotated[AdminSession, Depends(csrf_guard)]):
    row = db.get(Building, building_id)
    if not row: raise HTTPException(404, "Edificio no encontrado")
    if db.scalar(select(Apartment.id).where(Apartment.building_id == building_id).limit(1)):
        raise HTTPException(409, "No se puede eliminar el edificio mientras tenga departamentos asociados")
    db.delete(row); db.commit()
    return Response(status_code=204)


@app.get("/api/apartments", response_model=list[ApartmentOut])
def list_apartments(db: Db, state: str | None = None):
    query = select(Apartment).order_by(Apartment.building_id, Apartment.number)
    if state in {"Disponible", "Vendido"}: query = query.where(Apartment.state == state)
    return db.scalars(query).all()


@app.post("/api/apartments", response_model=ApartmentOut, status_code=201)
def create_apartment(data: ApartmentInput, db: Db, _auth: Annotated[AdminSession, Depends(csrf_guard)]):
    if not db.get(Building, data.building_id): raise HTTPException(404, "Edificio asociado no encontrado")
    if db.scalar(select(Apartment.id).where(Apartment.building_id == data.building_id, Apartment.number == data.number)):
        raise HTTPException(409, "El número ya existe en este edificio")
    row = Apartment(**data.model_dump()); db.add(row); db.commit(); db.refresh(row)
    return row


@app.get("/api/apartments/{apartment_id}", response_model=ApartmentOut)
def get_apartment(apartment_id: int, db: Db):
    row = db.get(Apartment, apartment_id)
    if not row: raise HTTPException(404, "Departamento no encontrado")
    return row


@app.put("/api/apartments/{apartment_id}", response_model=ApartmentOut)
def update_apartment(apartment_id: int, data: ApartmentInput, db: Db, _auth: Annotated[AdminSession, Depends(csrf_guard)]):
    row = db.get(Apartment, apartment_id)
    if not row: raise HTTPException(404, "Departamento no encontrado")
    if not db.get(Building, data.building_id): raise HTTPException(404, "Edificio asociado no encontrado")
    duplicate = db.scalar(select(Apartment.id).where(Apartment.building_id == data.building_id, Apartment.number == data.number, Apartment.id != apartment_id))
    if duplicate: raise HTTPException(409, "El número ya existe en este edificio")
    for key, value in data.model_dump().items(): setattr(row, key, value)
    db.commit(); db.refresh(row)
    return row


@app.delete("/api/apartments/{apartment_id}", status_code=204)
def delete_apartment(apartment_id: int, db: Db, _auth: Annotated[AdminSession, Depends(csrf_guard)]):
    row = db.get(Apartment, apartment_id)
    if not row: raise HTTPException(404, "Departamento no encontrado")
    db.delete(row); db.commit()
    return Response(status_code=204)
