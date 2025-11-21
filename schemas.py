from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Accounts(BaseModel):
    name: Optional[str]=None
    industry: Optional[str]=None
    website: Optional[str]=None
    owner_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadAccounts(BaseModel):
    name: Optional[str]=None
    industry: Optional[str]=None
    website: Optional[str]=None
    owner_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    account_id: Optional[int]=None
    owner_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadContacts(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    account_id: Optional[int]=None
    owner_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    name: Optional[str]=None
    amount: Optional[float]=None
    stage: Optional[str]=None
    account_id: Optional[int]=None
    owner_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadOpportunities(BaseModel):
    name: Optional[str]=None
    amount: Optional[float]=None
    stage: Optional[str]=None
    account_id: Optional[int]=None
    owner_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    due_date: Optional[Any]=None
    user_id: Optional[int]=None
    contact_id: Optional[int]=None
    opportunity_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadActivities(BaseModel):
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    due_date: Optional[Any]=None
    user_id: Optional[int]=None
    contact_id: Optional[int]=None
    opportunity_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostContacts(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    account_id: Optional[int]=None
    owner_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsId(BaseModel):
    id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    account_id: Optional[int]=None
    owner_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAccounts(BaseModel):
    name: Optional[str]=None
    industry: Optional[str]=None
    website: Optional[str]=None
    owner_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAccountsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    website: Optional[str]=None
    owner_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    name: Optional[str]=None
    amount: Optional[Any]=None
    stage: Optional[str]=None
    account_id: Optional[int]=None
    owner_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    due_date: Optional[str]=None
    user_id: Optional[int]=None
    contact_id: Optional[int]=None
    opportunity_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    activity_type: Optional[str]=None
    notes: Optional[str]=None
    due_date: Optional[str]=None
    user_id: Optional[int]=None
    contact_id: Optional[int]=None
    opportunity_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOpportunitiesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    amount: Optional[Any]=None
    stage: Optional[str]=None
    account_id: Optional[int]=None
    owner_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetContactsIdQueryParams(BaseModel):
    """Query parameter validation for get_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAccountsIdQueryParams(BaseModel):
    """Query parameter validation for get_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOpportunitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_opportunities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAccountsIdQueryParams(BaseModel):
    """Query parameter validation for delete_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOpportunitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_opportunities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
