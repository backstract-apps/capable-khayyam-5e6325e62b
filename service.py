from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_reading_progress(request: Request, db: Session):

    query = db.query(models.ReadingProgress)

    reading_progress_all = query.all()
    reading_progress_all = (
        [new_data.to_dict() for new_data in reading_progress_all]
        if reading_progress_all
        else reading_progress_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reading_progress_all": reading_progress_all},
    }
    return res


async def get_reading_progress_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ReadingProgress)
    query = query.filter(and_(models.ReadingProgress.id == id))

    reading_progress_one = query.first()

    reading_progress_one = (
        (
            reading_progress_one.to_dict()
            if hasattr(reading_progress_one, "to_dict")
            else vars(reading_progress_one)
        )
        if reading_progress_one
        else reading_progress_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reading_progress_one": reading_progress_one},
    }
    return res


async def post_reading_progress(
    request: Request,
    db: Session,
    raw_data: schemas.PostReadingProgress,
):
    profile_id: Union[int, float] = raw_data.profile_id
    story_id: Union[int, float] = raw_data.story_id
    last_page: Union[int, float] = raw_data.last_page
    is_completed: Union[int, float] = raw_data.is_completed

    record_to_be_added = {
        "story_id": story_id,
        "last_page": last_page,
        "profile_id": profile_id,
        "is_completed": is_completed,
    }
    new_reading_progress = models.ReadingProgress(**record_to_be_added)
    db.add(new_reading_progress)
    db.commit()
    db.refresh(new_reading_progress)
    reading_progress_inserted_record = new_reading_progress.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reading_progress_inserted_record": reading_progress_inserted_record},
    }
    return res


async def put_reading_progress_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReadingProgressId,
):
    id: Union[int, float] = raw_data.id
    profile_id: Union[int, float] = raw_data.profile_id
    story_id: Union[int, float] = raw_data.story_id
    last_page: Union[int, float] = raw_data.last_page
    is_completed: Union[int, float] = raw_data.is_completed

    query = db.query(models.ReadingProgress)
    query = query.filter(and_(models.ReadingProgress.id == id))
    reading_progress_edited_record = query.first()

    if reading_progress_edited_record:
        for key, value in {
            "id": id,
            "story_id": story_id,
            "last_page": last_page,
            "profile_id": profile_id,
            "is_completed": is_completed,
        }.items():
            setattr(reading_progress_edited_record, key, value)

        db.commit()

        db.refresh(reading_progress_edited_record)

        reading_progress_edited_record = (
            reading_progress_edited_record.to_dict()
            if hasattr(reading_progress_edited_record, "to_dict")
            else vars(reading_progress_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reading_progress_edited_record": reading_progress_edited_record},
    }
    return res


async def get_stories(request: Request, db: Session):

    query = db.query(models.Stories)

    stories_all = query.all()
    stories_all = (
        [new_data.to_dict() for new_data in stories_all] if stories_all else stories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stories_all": stories_all},
    }
    return res


async def get_stories_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Stories)
    query = query.filter(and_(models.Stories.id == id))

    stories_one = query.first()

    stories_one = (
        (
            stories_one.to_dict()
            if hasattr(stories_one, "to_dict")
            else vars(stories_one)
        )
        if stories_one
        else stories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stories_one": stories_one},
    }
    return res


async def post_stories(
    request: Request,
    db: Session,
    raw_data: schemas.PostStories,
):
    title: str = raw_data.title
    cover_image_url: str = raw_data.cover_image_url
    age_range: str = raw_data.age_range
    theme: str = raw_data.theme

    record_to_be_added = {
        "theme": theme,
        "title": title,
        "age_range": age_range,
        "cover_image_url": cover_image_url,
    }
    new_stories = models.Stories(**record_to_be_added)
    db.add(new_stories)
    db.commit()
    db.refresh(new_stories)
    stories_inserted_record = new_stories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stories_inserted_record": stories_inserted_record},
    }
    return res


async def put_stories_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStoriesId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    cover_image_url: str = raw_data.cover_image_url
    age_range: str = raw_data.age_range
    theme: str = raw_data.theme

    query = db.query(models.Stories)
    query = query.filter(and_(models.Stories.id == id))
    stories_edited_record = query.first()

    if stories_edited_record:
        for key, value in {
            "id": id,
            "theme": theme,
            "title": title,
            "age_range": age_range,
            "cover_image_url": cover_image_url,
        }.items():
            setattr(stories_edited_record, key, value)

        db.commit()

        db.refresh(stories_edited_record)

        stories_edited_record = (
            stories_edited_record.to_dict()
            if hasattr(stories_edited_record, "to_dict")
            else vars(stories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stories_edited_record": stories_edited_record},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def delete_stories_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Stories)
    query = query.filter(and_(models.Stories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        stories_deleted = record_to_delete.to_dict()
    else:
        stories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"stories_deleted": stories_deleted},
    }
    return res


async def delete_reading_progress_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ReadingProgress)
    query = query.filter(and_(models.ReadingProgress.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reading_progress_deleted = record_to_delete.to_dict()
    else:
        reading_progress_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reading_progress_deleted": reading_progress_deleted},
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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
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
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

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


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    age_range: str = raw_data.age_range
    total_stars: Union[int, float] = raw_data.total_stars

    record_to_be_added = {
        "user_id": user_id,
        "age_range": age_range,
        "total_stars": total_stars,
        "display_name": display_name,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    age_range: str = raw_data.age_range
    total_stars: Union[int, float] = raw_data.total_stars

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "age_range": age_range,
            "total_stars": total_stars,
            "display_name": display_name,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def get_story_pages(request: Request, db: Session):

    query = db.query(models.StoryPages)

    story_pages_all = query.all()
    story_pages_all = (
        [new_data.to_dict() for new_data in story_pages_all]
        if story_pages_all
        else story_pages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_pages_all": story_pages_all},
    }
    return res


async def get_story_pages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.StoryPages)
    query = query.filter(and_(models.StoryPages.id == id))

    story_pages_one = query.first()

    story_pages_one = (
        (
            story_pages_one.to_dict()
            if hasattr(story_pages_one, "to_dict")
            else vars(story_pages_one)
        )
        if story_pages_one
        else story_pages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_pages_one": story_pages_one},
    }
    return res


async def post_story_pages(
    request: Request,
    db: Session,
    raw_data: schemas.PostStoryPages,
):
    story_id: Union[int, float] = raw_data.story_id
    page_number: Union[int, float] = raw_data.page_number
    text_content: str = raw_data.text_content
    image_url: str = raw_data.image_url

    record_to_be_added = {
        "story_id": story_id,
        "image_url": image_url,
        "page_number": page_number,
        "text_content": text_content,
    }
    new_story_pages = models.StoryPages(**record_to_be_added)
    db.add(new_story_pages)
    db.commit()
    db.refresh(new_story_pages)
    story_pages_inserted_record = new_story_pages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_pages_inserted_record": story_pages_inserted_record},
    }
    return res


async def put_story_pages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStoryPagesId,
):
    id: Union[int, float] = raw_data.id
    story_id: Union[int, float] = raw_data.story_id
    page_number: Union[int, float] = raw_data.page_number
    text_content: str = raw_data.text_content
    image_url: str = raw_data.image_url

    query = db.query(models.StoryPages)
    query = query.filter(and_(models.StoryPages.id == id))
    story_pages_edited_record = query.first()

    if story_pages_edited_record:
        for key, value in {
            "id": id,
            "story_id": story_id,
            "image_url": image_url,
            "page_number": page_number,
            "text_content": text_content,
        }.items():
            setattr(story_pages_edited_record, key, value)

        db.commit()

        db.refresh(story_pages_edited_record)

        story_pages_edited_record = (
            story_pages_edited_record.to_dict()
            if hasattr(story_pages_edited_record, "to_dict")
            else vars(story_pages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_pages_edited_record": story_pages_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def delete_story_pages_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.StoryPages)
    query = query.filter(and_(models.StoryPages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        story_pages_deleted = record_to_delete.to_dict()
    else:
        story_pages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"story_pages_deleted": story_pages_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """xkQo2lnGwXaP6BmIFauAHxmFFA1BNh6kW7SiS6VcehU="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJraHVzaGlkaGFua2hhcjAwNkBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICI4YzY3NzZkZDIwZDc0NzFkODVlOWYzNjg5OTAwNTY1MSIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJLaHVzaGlEaGFua2hhciIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3Nzc5MzQwNywgImV4cGlyeV90aW1lIjogMTc3Nzc5MzQwN339C11D4BP9uKnHE8etEYs71wLXBt62Xelr3YlJ6ABfo3wM32jZ8VLuICVdIsMA2DZtyJqKQJjMOZYl814kQCEG",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_7b9f91a99c6f48beafc20d38fea7bfd4",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """xkQo2lnGwXaP6BmIFauAHxmFFA1BNh6kW7SiS6VcehU="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """xkQo2lnGwXaP6BmIFauAHxmFFA1BNh6kW7SiS6VcehU=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res
