from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if isinstance(date_string, datetime):
        return date_string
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


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_chat_conversations(
    request: Request,
    db: Session,
):

    query = db.query(models.ChatConversations)

    chat_conversations_all = query.all()
    chat_conversations_all = (
        [new_data.to_dict() for new_data in chat_conversations_all]
        if chat_conversations_all
        else chat_conversations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_conversations_all": chat_conversations_all},
    }
    return res


async def get_onboarding_responses(
    request: Request,
    db: Session,
):

    query = db.query(models.OnboardingResponses)

    onboarding_responses_all = query.all()
    onboarding_responses_all = (
        [new_data.to_dict() for new_data in onboarding_responses_all]
        if onboarding_responses_all
        else onboarding_responses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"onboarding_responses_all": onboarding_responses_all},
    }
    return res


async def get_user_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.UserProfiles)

    user_profiles_all = query.all()
    user_profiles_all = (
        [new_data.to_dict() for new_data in user_profiles_all]
        if user_profiles_all
        else user_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_all": user_profiles_all},
    }
    return res


async def get_wellness_content(
    request: Request,
    db: Session,
):

    query = db.query(models.WellnessContent)

    wellness_content_all = query.all()
    wellness_content_all = (
        [new_data.to_dict() for new_data in wellness_content_all]
        if wellness_content_all
        else wellness_content_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wellness_content_all": wellness_content_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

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


async def get_mood_entries(
    request: Request,
    db: Session,
):

    query = db.query(models.MoodEntries)

    mood_entries_all = query.all()
    mood_entries_all = (
        [new_data.to_dict() for new_data in mood_entries_all]
        if mood_entries_all
        else mood_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mood_entries_all": mood_entries_all},
    }
    return res


async def get_user_activities(
    request: Request,
    db: Session,
):

    query = db.query(models.UserActivities)

    user_activities_all = query.all()
    user_activities_all = (
        [new_data.to_dict() for new_data in user_activities_all]
        if user_activities_all
        else user_activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_activities_all": user_activities_all},
    }
    return res


async def get_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    user_profiles_one = query.first()

    user_profiles_one = (
        (
            user_profiles_one.to_dict()
            if hasattr(user_profiles_one, "to_dict")
            else vars(user_profiles_one)
        )
        if user_profiles_one
        else user_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_one": user_profiles_one},
    }
    return res


async def post_user_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    avatar_url: str = raw_data.avatar_url
    wellness_goals: str = raw_data.wellness_goals
    streak_count: Union[int, float] = raw_data.streak_count
    last_active_date_dt: str = convert_to_datetime(raw_data.last_active_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "avatar_url": avatar_url,
        "display_name": display_name,
        "streak_count": streak_count,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "wellness_goals": wellness_goals,
        "last_active_date_dt": last_active_date_dt,
    }
    new_user_profiles = models.UserProfiles(**record_to_be_added)
    db.add(new_user_profiles)
    db.commit()
    db.refresh(new_user_profiles)
    user_profiles_inserted_record = new_user_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_inserted_record": user_profiles_inserted_record},
    }
    return res


async def put_user_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    avatar_url: str = raw_data.avatar_url
    wellness_goals: str = raw_data.wellness_goals
    streak_count: Union[int, float] = raw_data.streak_count
    last_active_date_dt: str = convert_to_datetime(raw_data.last_active_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))
    user_profiles_edited_record = query.first()

    if user_profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "avatar_url": avatar_url,
            "display_name": display_name,
            "streak_count": streak_count,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "wellness_goals": wellness_goals,
            "last_active_date_dt": last_active_date_dt,
        }.items():
            setattr(user_profiles_edited_record, key, value)

        db.commit()

        db.refresh(user_profiles_edited_record)

        user_profiles_edited_record = (
            user_profiles_edited_record.to_dict()
            if hasattr(user_profiles_edited_record, "to_dict")
            else vars(user_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_edited_record": user_profiles_edited_record},
    }
    return res


async def delete_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_profiles_deleted = record_to_delete.to_dict()
    else:
        user_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_deleted": user_profiles_deleted},
    }
    return res


async def get_wellness_content_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.WellnessContent)
    query = query.filter(and_(models.WellnessContent.id == id))

    wellness_content_one = query.first()

    wellness_content_one = (
        (
            wellness_content_one.to_dict()
            if hasattr(wellness_content_one, "to_dict")
            else vars(wellness_content_one)
        )
        if wellness_content_one
        else wellness_content_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wellness_content_one": wellness_content_one},
    }
    return res


async def post_wellness_content(
    request: Request,
    db: Session,
    raw_data: schemas.PostWellnessContent,
):
    content_title: str = raw_data.content_title
    content_type: str = raw_data.content_type
    content_category: str = raw_data.content_category
    media_url: str = raw_data.media_url
    duration_seconds: Union[int, float] = raw_data.duration_seconds
    thumbnail_url: str = raw_data.thumbnail_url
    description: str = raw_data.description
    is_featured: Union[int, float] = raw_data.is_featured
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "media_url": media_url,
        "description": description,
        "is_featured": is_featured,
        "content_type": content_type,
        "content_title": content_title,
        "created_at_dt": created_at_dt,
        "thumbnail_url": thumbnail_url,
        "content_category": content_category,
        "duration_seconds": duration_seconds,
    }
    new_wellness_content = models.WellnessContent(**record_to_be_added)
    db.add(new_wellness_content)
    db.commit()
    db.refresh(new_wellness_content)
    wellness_content_inserted_record = new_wellness_content.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wellness_content_inserted_record": wellness_content_inserted_record},
    }
    return res


async def put_wellness_content_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWellnessContentId,
):
    id: str = raw_data.id
    content_title: str = raw_data.content_title
    content_type: str = raw_data.content_type
    content_category: str = raw_data.content_category
    media_url: str = raw_data.media_url
    duration_seconds: Union[int, float] = raw_data.duration_seconds
    thumbnail_url: str = raw_data.thumbnail_url
    description: str = raw_data.description
    is_featured: Union[int, float] = raw_data.is_featured
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.WellnessContent)
    query = query.filter(and_(models.WellnessContent.id == id))
    wellness_content_edited_record = query.first()

    if wellness_content_edited_record:
        for key, value in {
            "id": id,
            "media_url": media_url,
            "description": description,
            "is_featured": is_featured,
            "content_type": content_type,
            "content_title": content_title,
            "created_at_dt": created_at_dt,
            "thumbnail_url": thumbnail_url,
            "content_category": content_category,
            "duration_seconds": duration_seconds,
        }.items():
            setattr(wellness_content_edited_record, key, value)

        db.commit()

        db.refresh(wellness_content_edited_record)

        wellness_content_edited_record = (
            wellness_content_edited_record.to_dict()
            if hasattr(wellness_content_edited_record, "to_dict")
            else vars(wellness_content_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wellness_content_edited_record": wellness_content_edited_record},
    }
    return res


async def delete_wellness_content_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.WellnessContent)
    query = query.filter(and_(models.WellnessContent.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        wellness_content_deleted = record_to_delete.to_dict()
    else:
        wellness_content_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wellness_content_deleted": wellness_content_deleted},
    }
    return res


async def get_chat_conversations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ChatConversations)
    query = query.filter(and_(models.ChatConversations.id == id))

    chat_conversations_one = query.first()

    chat_conversations_one = (
        (
            chat_conversations_one.to_dict()
            if hasattr(chat_conversations_one, "to_dict")
            else vars(chat_conversations_one)
        )
        if chat_conversations_one
        else chat_conversations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_conversations_one": chat_conversations_one},
    }
    return res


async def post_chat_conversations(
    request: Request,
    db: Session,
    raw_data: schemas.PostChatConversations,
):
    user_id: Union[int, float] = raw_data.user_id
    session_title: str = raw_data.session_title
    messages_payload: str = raw_data.messages_payload
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "session_title": session_title,
        "updated_at_dt": updated_at_dt,
        "messages_payload": messages_payload,
    }
    new_chat_conversations = models.ChatConversations(**record_to_be_added)
    db.add(new_chat_conversations)
    db.commit()
    db.refresh(new_chat_conversations)
    chat_conversations_inserted_record = new_chat_conversations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "chat_conversations_inserted_record": chat_conversations_inserted_record
        },
    }
    return res


async def put_chat_conversations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutChatConversationsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    session_title: str = raw_data.session_title
    messages_payload: str = raw_data.messages_payload
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.ChatConversations)
    query = query.filter(and_(models.ChatConversations.id == id))
    chat_conversations_edited_record = query.first()

    if chat_conversations_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "session_title": session_title,
            "updated_at_dt": updated_at_dt,
            "messages_payload": messages_payload,
        }.items():
            setattr(chat_conversations_edited_record, key, value)

        db.commit()

        db.refresh(chat_conversations_edited_record)

        chat_conversations_edited_record = (
            chat_conversations_edited_record.to_dict()
            if hasattr(chat_conversations_edited_record, "to_dict")
            else vars(chat_conversations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_conversations_edited_record": chat_conversations_edited_record},
    }
    return res


async def delete_chat_conversations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ChatConversations)
    query = query.filter(and_(models.ChatConversations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        chat_conversations_deleted = record_to_delete.to_dict()
    else:
        chat_conversations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_conversations_deleted": chat_conversations_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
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
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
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


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJrb3JhcGF0aXNvd215YXNyaThAZ21haWwuY29tIiwgInVzZXJfaWQiOiAiODZiZDgyYzhkMGFkNDkyOTg2Mzc1ZmI0YzEyOTlhMDkiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjEwMSIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiU293bXlhc3JpS29yYXBhdGkiLCAic2lnbnVwX3F1ZXN0aW9uIjogMywgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3ODIzODQxMTQsICJleHBpcnlfdGltZSI6IDE3ODIzODQxMTR97a6BhOus7icWDj0B6ifLwrE0qjbZEj3WDsmaFplVu78lJvYUYVjLBJYAuICRrYbAGPPzlB-lImIOFUU0Xlp1Bg",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_ce2c5472ced74b07806281ad9930c804",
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


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """6YpbE4qbjqWvXB6fe-kthvy0w2BMY2XkGJ619hTIwVk=""",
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

    secret_key = """6YpbE4qbjqWvXB6fe-kthvy0w2BMY2XkGJ619hTIwVk="""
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


async def get_mood_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MoodEntries)
    query = query.filter(and_(models.MoodEntries.id == id))

    mood_entries_one = query.first()

    mood_entries_one = (
        (
            mood_entries_one.to_dict()
            if hasattr(mood_entries_one, "to_dict")
            else vars(mood_entries_one)
        )
        if mood_entries_one
        else mood_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mood_entries_one": mood_entries_one},
    }
    return res


async def post_mood_entries(
    request: Request,
    db: Session,
    raw_data: schemas.PostMoodEntries,
):
    user_id: Union[int, float] = raw_data.user_id
    mood_score: Union[int, float] = raw_data.mood_score
    mood_label: str = raw_data.mood_label
    journal_note: str = raw_data.journal_note
    logged_at_dt: str = convert_to_datetime(raw_data.logged_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "mood_label": mood_label,
        "mood_score": mood_score,
        "journal_note": journal_note,
        "logged_at_dt": logged_at_dt,
        "created_at_dt": created_at_dt,
    }
    new_mood_entries = models.MoodEntries(**record_to_be_added)
    db.add(new_mood_entries)
    db.commit()
    db.refresh(new_mood_entries)
    mood_entries_inserted_record = new_mood_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mood_entries_inserted_record": mood_entries_inserted_record},
    }
    return res


async def put_mood_entries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMoodEntriesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    mood_score: Union[int, float] = raw_data.mood_score
    mood_label: str = raw_data.mood_label
    journal_note: str = raw_data.journal_note
    logged_at_dt: str = convert_to_datetime(raw_data.logged_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MoodEntries)
    query = query.filter(and_(models.MoodEntries.id == id))
    mood_entries_edited_record = query.first()

    if mood_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "mood_label": mood_label,
            "mood_score": mood_score,
            "journal_note": journal_note,
            "logged_at_dt": logged_at_dt,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(mood_entries_edited_record, key, value)

        db.commit()

        db.refresh(mood_entries_edited_record)

        mood_entries_edited_record = (
            mood_entries_edited_record.to_dict()
            if hasattr(mood_entries_edited_record, "to_dict")
            else vars(mood_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mood_entries_edited_record": mood_entries_edited_record},
    }
    return res


async def delete_mood_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MoodEntries)
    query = query.filter(and_(models.MoodEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mood_entries_deleted = record_to_delete.to_dict()
    else:
        mood_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mood_entries_deleted": mood_entries_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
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

    secret_key = """6YpbE4qbjqWvXB6fe-kthvy0w2BMY2XkGJ619hTIwVk="""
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


async def get_onboarding_responses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OnboardingResponses)
    query = query.filter(and_(models.OnboardingResponses.id == id))

    onboarding_responses_one = query.first()

    onboarding_responses_one = (
        (
            onboarding_responses_one.to_dict()
            if hasattr(onboarding_responses_one, "to_dict")
            else vars(onboarding_responses_one)
        )
        if onboarding_responses_one
        else onboarding_responses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"onboarding_responses_one": onboarding_responses_one},
    }
    return res


async def post_onboarding_responses(
    request: Request,
    db: Session,
    raw_data: schemas.PostOnboardingResponses,
):
    user_id: Union[int, float] = raw_data.user_id
    stress_triggers: str = raw_data.stress_triggers
    wellness_goals: str = raw_data.wellness_goals
    content_preferences: str = raw_data.content_preferences
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "wellness_goals": wellness_goals,
        "completed_at_dt": completed_at_dt,
        "stress_triggers": stress_triggers,
        "content_preferences": content_preferences,
    }
    new_onboarding_responses = models.OnboardingResponses(**record_to_be_added)
    db.add(new_onboarding_responses)
    db.commit()
    db.refresh(new_onboarding_responses)
    onboarding_responses_inserted_record = new_onboarding_responses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "onboarding_responses_inserted_record": onboarding_responses_inserted_record
        },
    }
    return res


async def put_onboarding_responses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOnboardingResponsesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    stress_triggers: str = raw_data.stress_triggers
    wellness_goals: str = raw_data.wellness_goals
    content_preferences: str = raw_data.content_preferences
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.OnboardingResponses)
    query = query.filter(and_(models.OnboardingResponses.id == id))
    onboarding_responses_edited_record = query.first()

    if onboarding_responses_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "wellness_goals": wellness_goals,
            "completed_at_dt": completed_at_dt,
            "stress_triggers": stress_triggers,
            "content_preferences": content_preferences,
        }.items():
            setattr(onboarding_responses_edited_record, key, value)

        db.commit()

        db.refresh(onboarding_responses_edited_record)

        onboarding_responses_edited_record = (
            onboarding_responses_edited_record.to_dict()
            if hasattr(onboarding_responses_edited_record, "to_dict")
            else vars(onboarding_responses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "onboarding_responses_edited_record": onboarding_responses_edited_record
        },
    }
    return res


async def delete_onboarding_responses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OnboardingResponses)
    query = query.filter(and_(models.OnboardingResponses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        onboarding_responses_deleted = record_to_delete.to_dict()
    else:
        onboarding_responses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"onboarding_responses_deleted": onboarding_responses_deleted},
    }
    return res


async def get_user_activities_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserActivities)
    query = query.filter(and_(models.UserActivities.id == id))

    user_activities_one = query.first()

    user_activities_one = (
        (
            user_activities_one.to_dict()
            if hasattr(user_activities_one, "to_dict")
            else vars(user_activities_one)
        )
        if user_activities_one
        else user_activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_activities_one": user_activities_one},
    }
    return res


async def post_user_activities(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserActivities,
):
    user_id: Union[int, float] = raw_data.user_id
    content_id: Union[int, float] = raw_data.content_id
    activity_type: str = raw_data.activity_type
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "content_id": content_id,
        "activity_type": activity_type,
        "created_at_dt": created_at_dt,
        "completed_at_dt": completed_at_dt,
    }
    new_user_activities = models.UserActivities(**record_to_be_added)
    db.add(new_user_activities)
    db.commit()
    db.refresh(new_user_activities)
    user_activities_inserted_record = new_user_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_activities_inserted_record": user_activities_inserted_record},
    }
    return res


async def put_user_activities_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserActivitiesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    content_id: Union[int, float] = raw_data.content_id
    activity_type: str = raw_data.activity_type
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserActivities)
    query = query.filter(and_(models.UserActivities.id == id))
    user_activities_edited_record = query.first()

    if user_activities_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "content_id": content_id,
            "activity_type": activity_type,
            "created_at_dt": created_at_dt,
            "completed_at_dt": completed_at_dt,
        }.items():
            setattr(user_activities_edited_record, key, value)

        db.commit()

        db.refresh(user_activities_edited_record)

        user_activities_edited_record = (
            user_activities_edited_record.to_dict()
            if hasattr(user_activities_edited_record, "to_dict")
            else vars(user_activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_activities_edited_record": user_activities_edited_record},
    }
    return res


async def delete_user_activities_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserActivities)
    query = query.filter(and_(models.UserActivities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_activities_deleted = record_to_delete.to_dict()
    else:
        user_activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_activities_deleted": user_activities_deleted},
    }
    return res
