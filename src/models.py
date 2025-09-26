from typing import Optional
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime,Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
import datetime

db = SQLAlchemy()


class User(db.Model):
    
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    name: Mapped[str] = mapped_column(String(25), nullable=False)
    lastname: Mapped[str] = mapped_column(String(25), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(100), nullable=False)
    subscription_data: Mapped[datetime.datetime] = mapped_column(DateTime, default=datetime.datetime.utcnow)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    
    favorites: Mapped[list["Favorites"]] = relationship(back_populates="user")

    def serialize(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "lastname": self.lastname,
            "email": self.email,
            "subscription_data": self.subscription_data.isoformat(),
            "is_active": self.is_active
        }
    
class Planet(db.Model):
    
    __tablename__ = 'planets'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    name: Mapped[str] = mapped_column(String(50), nullable=False)
    weather: Mapped[str] = mapped_column(String(100), nullable=False)
    climate: Mapped[str] = mapped_column(String(100),  nullable=False)
    terrain: Mapped[str] = mapped_column(String(120), nullable=True)
    population: Mapped[int] = mapped_column(Integer)


    favorites: Mapped[list["Favorites"]] = relationship(back_populates="planet")

    
    def serialize(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "weather": self.weather,
            "climate": self.climate,
            "terrain": self.terrain,
            "population": self.population
        }

class Character(db.Model):
    
    __tablename__ = 'characters'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    name: Mapped[str] = mapped_column(String(50), nullable=False)
    gender: Mapped[Optional[str]] = mapped_column(String(20))
    birth: Mapped[Optional[str]] = mapped_column(String(20))

    favorites: Mapped[list["Favorites"]] = relationship(back_populates="character")

    def serialize(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "gender": self.gender,
            "birth": self.birth
        }

class Favorites(db.Model):
    
    __tablename__ = 'favorites'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'), nullable=False)
    planet_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey('planets.id'), nullable=True)
    character_id: Mapped[Optional[int]] = mapped_column(Integer, ForeignKey('characters.id'), nullable=True)

    user: Mapped["User"] = relationship(back_populates="favorites")
    character: Mapped[Optional["Character"]] = relationship(back_populates="favorites")
    planet: Mapped[Optional["Planet"]] = relationship(back_populates="favorites")

    
    def serialize(self) -> dict:
        return {
            "id": self.id,
            "user_id": self.user_id,
            "planet_id": self.planet_id,
            "character_id": self.character_id
        }
