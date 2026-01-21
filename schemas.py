from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    age: Optional[int]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    age: Optional[int]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Photos(BaseModel):
    user_id: Optional[int]=None
    url: Optional[str]=None
    sort_order: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadPhotos(BaseModel):
    user_id: Optional[int]=None
    url: Optional[str]=None
    sort_order: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMatches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reports(BaseModel):
    reporting_user_id: Optional[int]=None
    reported_user_id: Optional[int]=None
    reason: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReports(BaseModel):
    reporting_user_id: Optional[int]=None
    reported_user_id: Optional[int]=None
    reason: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    age: Optional[int]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPhotos(BaseModel):
    user_id: Optional[int]=None
    url: Optional[str]=None
    sort_order: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPhotosId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    url: Optional[str]=None
    sort_order: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchesId(BaseModel):
    id: int = Field(...)
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReportsId(BaseModel):
    id: int = Field(...)
    reporting_user_id: Optional[int]=None
    reported_user_id: Optional[int]=None
    reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: int = Field(...)
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReports(BaseModel):
    reporting_user_id: Optional[int]=None
    reported_user_id: Optional[int]=None
    reason: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    age: Optional[int]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePhotosIdQueryParams(BaseModel):
    """Query parameter validation for delete_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPhotosIdQueryParams(BaseModel):
    """Query parameter validation for get_photos_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
