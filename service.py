from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_static_talent_costs(request: Request, db: Session):

    query = db.query(models.StaticTalentCosts)

    static_talent_costs_all = query.all()
    static_talent_costs_all = (
        [new_data.to_dict() for new_data in static_talent_costs_all]
        if static_talent_costs_all
        else static_talent_costs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"static_talent_costs_all": static_talent_costs_all},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_static_items(request: Request, db: Session):

    query = db.query(models.StaticItems)

    static_items_all = query.all()
    static_items_all = (
        [new_data.to_dict() for new_data in static_items_all]
        if static_items_all
        else static_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"static_items_all": static_items_all},
    }
    return res


async def get_user_characters(request: Request, db: Session):

    query = db.query(models.UserCharacters)

    user_characters_all = query.all()
    user_characters_all = (
        [new_data.to_dict() for new_data in user_characters_all]
        if user_characters_all
        else user_characters_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_characters_all": user_characters_all},
    }
    return res


async def get_static_talent_costs_character_item_id(
    request: Request, db: Session, character_item_id: Union[int, float]
):

    query = db.query(models.StaticTalentCosts)
    query = query.filter(
        and_(models.StaticTalentCosts.character_item_id == character_item_id)
    )

    static_talent_costs_one = query.first()

    static_talent_costs_one = (
        (
            static_talent_costs_one.to_dict()
            if hasattr(static_talent_costs_one, "to_dict")
            else vars(static_talent_costs_one)
        )
        if static_talent_costs_one
        else static_talent_costs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"static_talent_costs_one": static_talent_costs_one},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_user_characters_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UserCharacters)
    query = query.filter(and_(models.UserCharacters.id == id))

    user_characters_one = query.first()

    user_characters_one = (
        (
            user_characters_one.to_dict()
            if hasattr(user_characters_one, "to_dict")
            else vars(user_characters_one)
        )
        if user_characters_one
        else user_characters_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_characters_one": user_characters_one},
    }
    return res


async def get_static_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.StaticItems)
    query = query.filter(and_(models.StaticItems.id == id))

    static_items_one = query.first()

    static_items_one = (
        (
            static_items_one.to_dict()
            if hasattr(static_items_one, "to_dict")
            else vars(static_items_one)
        )
        if static_items_one
        else static_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"static_items_one": static_items_one},
    }
    return res


async def post_material_inventory(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaterialInventory,
):
    user_id: Union[int, float] = raw_data.user_id
    static_item_id: Union[int, float] = raw_data.static_item_id
    quantity: Union[int, float] = raw_data.quantity
    last_updated_dt: str = convert_to_datetime(raw_data.last_updated_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "quantity": quantity,
        "created_at_dt": created_at_dt,
        "static_item_id": static_item_id,
        "last_updated_dt": last_updated_dt,
    }
    new_material_inventory = models.MaterialInventory(**record_to_be_added)
    db.add(new_material_inventory)
    db.commit()
    # db.refresh(new_material_inventory)
    material_inventory_inserted_record = new_material_inventory.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "material_inventory_inserted_record": material_inventory_inserted_record
        },
    }
    return res


async def post_static_talent_costs(
    request: Request,
    db: Session,
    raw_data: schemas.PostStaticTalentCosts,
):
    character_item_id: Union[int, float] = raw_data.character_item_id
    material_item_id: Union[int, float] = raw_data.material_item_id
    talent_type: str = raw_data.talent_type
    level_required: Union[int, float] = raw_data.level_required
    quantity_required: Union[int, float] = raw_data.quantity_required
    mora_cost: Union[int, float] = raw_data.mora_cost

    record_to_be_added = {
        "mora_cost": mora_cost,
        "talent_type": talent_type,
        "level_required": level_required,
        "material_item_id": material_item_id,
        "character_item_id": character_item_id,
        "quantity_required": quantity_required,
    }
    new_static_talent_costs = models.StaticTalentCosts(**record_to_be_added)
    db.add(new_static_talent_costs)
    db.commit()
    # db.refresh(new_static_talent_costs)
    static_talent_costs_inserted_record = new_static_talent_costs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "static_talent_costs_inserted_record": static_talent_costs_inserted_record
        },
    }
    return res


async def post_user_characters(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserCharacters,
):
    user_id: Union[int, float] = raw_data.user_id
    static_item_id: Union[int, float] = raw_data.static_item_id
    current_na: Union[int, float] = raw_data.current_na
    target_na: Union[int, float] = raw_data.target_na
    current_skill: Union[int, float] = raw_data.current_skill
    target_skill: Union[int, float] = raw_data.target_skill
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "target_na": target_na,
        "current_na": current_na,
        "target_skill": target_skill,
        "created_at_dt": created_at_dt,
        "current_skill": current_skill,
        "static_item_id": static_item_id,
    }
    new_user_characters = models.UserCharacters(**record_to_be_added)
    db.add(new_user_characters)
    db.commit()
    # db.refresh(new_user_characters)
    user_characters_inserted_record = new_user_characters.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_characters_inserted_record": user_characters_inserted_record},
    }
    return res


async def post_static_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostStaticItems,
):
    name: str = raw_data.name
    item_type: str = raw_data.item_type
    rarity: Union[int, float] = raw_data.rarity
    source_location: str = raw_data.source_location
    material_category: str = raw_data.material_category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "rarity": rarity,
        "item_type": item_type,
        "created_at_dt": created_at_dt,
        "source_location": source_location,
        "material_category": material_category,
    }
    new_static_items = models.StaticItems(**record_to_be_added)
    db.add(new_static_items)
    db.commit()
    # db.refresh(new_static_items)
    static_items_inserted_record = new_static_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"static_items_inserted_record": static_items_inserted_record},
    }
    return res


async def put_static_talent_costs_character_item_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStaticTalentCostsCharacterItemId,
):
    character_item_id: Union[int, float] = raw_data.character_item_id
    material_item_id: Union[int, float] = raw_data.material_item_id
    talent_type: str = raw_data.talent_type
    level_required: Union[int, float] = raw_data.level_required
    quantity_required: Union[int, float] = raw_data.quantity_required
    mora_cost: Union[int, float] = raw_data.mora_cost

    query = db.query(models.StaticTalentCosts)
    query = query.filter(
        and_(models.StaticTalentCosts.character_item_id == character_item_id)
    )
    static_talent_costs_edited_record = query.first()

    if static_talent_costs_edited_record:
        for key, value in {
            "mora_cost": mora_cost,
            "talent_type": talent_type,
            "level_required": level_required,
            "material_item_id": material_item_id,
            "character_item_id": character_item_id,
            "quantity_required": quantity_required,
        }.items():
            setattr(static_talent_costs_edited_record, key, value)

        db.commit()

        # db.refresh(static_talent_costs_edited_record)

        static_talent_costs_edited_record = (
            static_talent_costs_edited_record.to_dict()
            if hasattr(static_talent_costs_edited_record, "to_dict")
            else vars(static_talent_costs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "static_talent_costs_edited_record": static_talent_costs_edited_record
        },
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    username: str = raw_data.username
    region: str = raw_data.region
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "region": region,
            "password": password,
            "username": username,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_material_inventory_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaterialInventoryId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    static_item_id: Union[int, float] = raw_data.static_item_id
    quantity: Union[int, float] = raw_data.quantity
    last_updated_dt: str = convert_to_datetime(raw_data.last_updated_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MaterialInventory)
    query = query.filter(and_(models.MaterialInventory.id == id))
    material_inventory_edited_record = query.first()

    if material_inventory_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "quantity": quantity,
            "created_at_dt": created_at_dt,
            "static_item_id": static_item_id,
            "last_updated_dt": last_updated_dt,
        }.items():
            setattr(material_inventory_edited_record, key, value)

        db.commit()

        # db.refresh(material_inventory_edited_record)

        material_inventory_edited_record = (
            material_inventory_edited_record.to_dict()
            if hasattr(material_inventory_edited_record, "to_dict")
            else vars(material_inventory_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"material_inventory_edited_record": material_inventory_edited_record},
    }
    return res


async def put_user_characters_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserCharactersId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    static_item_id: Union[int, float] = raw_data.static_item_id
    current_na: Union[int, float] = raw_data.current_na
    target_na: Union[int, float] = raw_data.target_na
    current_skill: Union[int, float] = raw_data.current_skill
    target_skill: Union[int, float] = raw_data.target_skill
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserCharacters)
    query = query.filter(and_(models.UserCharacters.id == id))
    user_characters_edited_record = query.first()

    if user_characters_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "target_na": target_na,
            "current_na": current_na,
            "target_skill": target_skill,
            "created_at_dt": created_at_dt,
            "current_skill": current_skill,
            "static_item_id": static_item_id,
        }.items():
            setattr(user_characters_edited_record, key, value)

        db.commit()

        # db.refresh(user_characters_edited_record)

        user_characters_edited_record = (
            user_characters_edited_record.to_dict()
            if hasattr(user_characters_edited_record, "to_dict")
            else vars(user_characters_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_characters_edited_record": user_characters_edited_record},
    }
    return res


async def put_static_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStaticItemsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    item_type: str = raw_data.item_type
    rarity: Union[int, float] = raw_data.rarity
    source_location: str = raw_data.source_location
    material_category: str = raw_data.material_category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.StaticItems)
    query = query.filter(and_(models.StaticItems.id == id))
    static_items_edited_record = query.first()

    if static_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "rarity": rarity,
            "item_type": item_type,
            "created_at_dt": created_at_dt,
            "source_location": source_location,
            "material_category": material_category,
        }.items():
            setattr(static_items_edited_record, key, value)

        db.commit()

        # db.refresh(static_items_edited_record)

        static_items_edited_record = (
            static_items_edited_record.to_dict()
            if hasattr(static_items_edited_record, "to_dict")
            else vars(static_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"static_items_edited_record": static_items_edited_record},
    }
    return res


async def delete_static_talent_costs_character_item_id(
    request: Request, db: Session, character_item_id: Union[int, float]
):

    query = db.query(models.StaticTalentCosts)
    query = query.filter(
        and_(models.StaticTalentCosts.character_item_id == character_item_id)
    )

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        static_talent_costs_deleted = record_to_delete.to_dict()
    else:
        static_talent_costs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"static_talent_costs_deleted": static_talent_costs_deleted},
    }
    return res


async def delete_material_inventory_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaterialInventory)
    query = query.filter(and_(models.MaterialInventory.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        material_inventory_deleted = record_to_delete.to_dict()
    else:
        material_inventory_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"material_inventory_deleted": material_inventory_deleted},
    }
    return res


async def delete_user_characters_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.UserCharacters)
    query = query.filter(and_(models.UserCharacters.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_characters_deleted = record_to_delete.to_dict()
    else:
        user_characters_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_characters_deleted": user_characters_deleted},
    }
    return res


async def delete_static_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.StaticItems)
    query = query.filter(and_(models.StaticItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        static_items_deleted = record_to_delete.to_dict()
    else:
        static_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"static_items_deleted": static_items_deleted},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    username: str = raw_data.username
    region: str = raw_data.region
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "region": region,
        "password": password,
        "username": username,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_material_inventory(request: Request, db: Session):

    query = db.query(models.MaterialInventory)

    material_inventory_all = query.all()
    material_inventory_all = (
        [new_data.to_dict() for new_data in material_inventory_all]
        if material_inventory_all
        else material_inventory_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"material_inventory_all": material_inventory_all},
    }
    return res


async def get_material_inventory_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaterialInventory)
    query = query.filter(and_(models.MaterialInventory.id == id))

    material_inventory_one = query.first()

    material_inventory_one = (
        (
            material_inventory_one.to_dict()
            if hasattr(material_inventory_one, "to_dict")
            else vars(material_inventory_one)
        )
        if material_inventory_one
        else material_inventory_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"material_inventory_one": material_inventory_one},
    }
    return res
