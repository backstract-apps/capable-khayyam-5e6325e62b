from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    age_range: Optional[str]=None
    total_stars: Optional[Union[int, float]]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    age_range: Optional[str]=None
    total_stars: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Stories(BaseModel):
    title: Optional[str]=None
    cover_image_url: Optional[str]=None
    age_range: Optional[str]=None
    theme: Optional[str]=None


class ReadStories(BaseModel):
    title: Optional[str]=None
    cover_image_url: Optional[str]=None
    age_range: Optional[str]=None
    theme: Optional[str]=None
    class Config:
        from_attributes = True


class StoryPages(BaseModel):
    story_id: Optional[Union[int, float]]=None
    page_number: Optional[Union[int, float]]=None
    text_content: Optional[str]=None
    image_url: Optional[str]=None


class ReadStoryPages(BaseModel):
    story_id: Optional[Union[int, float]]=None
    page_number: Optional[Union[int, float]]=None
    text_content: Optional[str]=None
    image_url: Optional[str]=None
    class Config:
        from_attributes = True


class ReadingProgress(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    story_id: Optional[Union[int, float]]=None
    last_page: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None


class ReadReadingProgress(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    story_id: Optional[Union[int, float]]=None
    last_page: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostReadingProgress(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    story_id: Optional[Union[int, float]]=None
    last_page: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutReadingProgressId(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Optional[Union[int, float]]=None
    story_id: Optional[Union[int, float]]=None
    last_page: Optional[Union[int, float]]=None
    is_completed: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostStories(BaseModel):
    title: Optional[str]=None
    cover_image_url: Optional[str]=None
    age_range: Optional[str]=None
    theme: Optional[str]=None

    class Config:
        from_attributes = True



class PutStoriesId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    cover_image_url: Optional[str]=None
    age_range: Optional[str]=None
    theme: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    age_range: Optional[str]=None
    total_stars: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    age_range: Optional[str]=None
    total_stars: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostStoryPages(BaseModel):
    story_id: Optional[Union[int, float]]=None
    page_number: Optional[Union[int, float]]=None
    text_content: Optional[str]=None
    image_url: Optional[str]=None

    class Config:
        from_attributes = True



class PutStoryPagesId(BaseModel):
    id: Union[int, float] = Field(...)
    story_id: Optional[Union[int, float]]=None
    page_number: Optional[Union[int, float]]=None
    text_content: Optional[str]=None
    image_url: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetReadingProgressIdQueryParams(BaseModel):
    """Query parameter validation for get_reading_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_stories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_stories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReadingProgressIdQueryParams(BaseModel):
    """Query parameter validation for delete_reading_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStoryPagesIdQueryParams(BaseModel):
    """Query parameter validation for get_story_pages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStoryPagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_story_pages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
