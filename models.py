from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password = Column(String, primary_key=False )
    username = Column(String, primary_key=False )
    region = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class StaticItems(Base):
    __tablename__ = 'static_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    item_type = Column(String, primary_key=False )
    rarity = Column(Integer, primary_key=False )
    source_location = Column(String, primary_key=False )
    material_category = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class UserCharacters(Base):
    __tablename__ = 'user_characters'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    static_item_id = Column(Integer, primary_key=False )
    current_na = Column(Integer, primary_key=False )
    target_na = Column(Integer, primary_key=False )
    current_skill = Column(Integer, primary_key=False )
    target_skill = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class MaterialInventory(Base):
    __tablename__ = 'material_inventory'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    static_item_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    last_updated_dt = Column(DateTime, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class StaticTalentCosts(Base):
    __tablename__ = 'static_talent_costs'
    character_item_id = Column(Integer, primary_key=True )
    material_item_id = Column(Integer, primary_key=True )
    talent_type = Column(String, primary_key=True )
    level_required = Column(Integer, primary_key=True )
    quantity_required = Column(Integer, primary_key=False )
    mora_cost = Column(Integer, primary_key=False )


