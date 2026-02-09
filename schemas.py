from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    region: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    region: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StaticItems(BaseModel):
    name: Optional[str]=None
    item_type: Optional[str]=None
    rarity: Optional[Union[int, float]]=None
    source_location: Optional[str]=None
    material_category: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadStaticItems(BaseModel):
    name: Optional[str]=None
    item_type: Optional[str]=None
    rarity: Optional[Union[int, float]]=None
    source_location: Optional[str]=None
    material_category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserCharacters(BaseModel):
    user_id: Optional[Union[int, float]]=None
    static_item_id: Optional[Union[int, float]]=None
    current_na: Optional[Union[int, float]]=None
    target_na: Optional[Union[int, float]]=None
    current_skill: Optional[Union[int, float]]=None
    target_skill: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserCharacters(BaseModel):
    user_id: Optional[Union[int, float]]=None
    static_item_id: Optional[Union[int, float]]=None
    current_na: Optional[Union[int, float]]=None
    target_na: Optional[Union[int, float]]=None
    current_skill: Optional[Union[int, float]]=None
    target_skill: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MaterialInventory(BaseModel):
    user_id: Optional[Union[int, float]]=None
    static_item_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    last_updated_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMaterialInventory(BaseModel):
    user_id: Optional[Union[int, float]]=None
    static_item_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    last_updated_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StaticTalentCosts(BaseModel):
    character_item_id: int
    material_item_id: int
    talent_type: str
    level_required: int
    quantity_required: Optional[Union[int, float]]=None
    mora_cost: Optional[Union[int, float]]=None


class ReadStaticTalentCosts(BaseModel):
    character_item_id: int
    material_item_id: int
    talent_type: str
    level_required: int
    quantity_required: Optional[Union[int, float]]=None
    mora_cost: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostMaterialInventory(BaseModel):
    user_id: Optional[Union[int, float]]=None
    static_item_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    last_updated_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStaticTalentCosts(BaseModel):
    character_item_id: Union[int, float] = Field(...)
    material_item_id: Union[int, float] = Field(...)
    talent_type: str = Field(..., max_length=100)
    level_required: Union[int, float] = Field(...)
    quantity_required: Optional[Union[int, float]]=None
    mora_cost: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostUserCharacters(BaseModel):
    user_id: Optional[Union[int, float]]=None
    static_item_id: Optional[Union[int, float]]=None
    current_na: Optional[Union[int, float]]=None
    target_na: Optional[Union[int, float]]=None
    current_skill: Optional[Union[int, float]]=None
    target_skill: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStaticItems(BaseModel):
    name: Optional[str]=None
    item_type: Optional[str]=None
    rarity: Optional[Union[int, float]]=None
    source_location: Optional[str]=None
    material_category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStaticTalentCostsCharacterItemId(BaseModel):
    character_item_id: Union[int, float] = Field(...)
    material_item_id: Union[int, float] = Field(...)
    talent_type: str = Field(..., max_length=100)
    level_required: Union[int, float] = Field(...)
    quantity_required: Optional[Union[int, float]]=None
    mora_cost: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    region: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMaterialInventoryId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    static_item_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    last_updated_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserCharactersId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    static_item_id: Optional[Union[int, float]]=None
    current_na: Optional[Union[int, float]]=None
    target_na: Optional[Union[int, float]]=None
    current_skill: Optional[Union[int, float]]=None
    target_skill: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStaticItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    item_type: Optional[str]=None
    rarity: Optional[Union[int, float]]=None
    source_location: Optional[str]=None
    material_category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    region: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStaticTalentCostsCharacterItemIdQueryParams(BaseModel):
    """Query parameter validation for get_static_talent_costs_character_item_id"""
    character_item_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserCharactersIdQueryParams(BaseModel):
    """Query parameter validation for get_user_characters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStaticItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_static_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStaticTalentCostsCharacterItemIdQueryParams(BaseModel):
    """Query parameter validation for delete_static_talent_costs_character_item_id"""
    character_item_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteMaterialInventoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_material_inventory_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserCharactersIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_characters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStaticItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_static_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMaterialInventoryIdQueryParams(BaseModel):
    """Query parameter validation for get_material_inventory_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
