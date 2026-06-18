from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ChatConversations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_title: Optional[str]=None
    messages_payload: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadChatConversations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_title: Optional[str]=None
    messages_payload: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MoodEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    mood_score: Optional[Union[int, float]]=None
    mood_label: Optional[str]=None
    journal_note: Optional[str]=None
    logged_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMoodEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    mood_score: Optional[Union[int, float]]=None
    mood_label: Optional[str]=None
    journal_note: Optional[str]=None
    logged_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OnboardingResponses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    stress_triggers: Optional[str]=None
    wellness_goals: Optional[str]=None
    content_preferences: Optional[str]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadOnboardingResponses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    stress_triggers: Optional[str]=None
    wellness_goals: Optional[str]=None
    content_preferences: Optional[str]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserActivities(BaseModel):
    user_id: Optional[Union[int, float]]=None
    content_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadUserActivities(BaseModel):
    user_id: Optional[Union[int, float]]=None
    content_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    wellness_goals: Optional[str]=None
    streak_count: Optional[Union[int, float]]=None
    last_active_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    wellness_goals: Optional[str]=None
    streak_count: Optional[Union[int, float]]=None
    last_active_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WellnessContent(BaseModel):
    content_title: Optional[str]=None
    content_type: Optional[str]=None
    content_category: Optional[str]=None
    media_url: Optional[str]=None
    duration_seconds: Optional[Union[int, float]]=None
    thumbnail_url: Optional[str]=None
    description: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadWellnessContent(BaseModel):
    content_title: Optional[str]=None
    content_type: Optional[str]=None
    content_category: Optional[str]=None
    media_url: Optional[str]=None
    duration_seconds: Optional[Union[int, float]]=None
    thumbnail_url: Optional[str]=None
    description: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    wellness_goals: Optional[str]=None
    streak_count: Optional[Union[int, float]]=None
    last_active_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    wellness_goals: Optional[str]=None
    streak_count: Optional[Union[int, float]]=None
    last_active_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWellnessContent(BaseModel):
    content_title: Optional[str]=None
    content_type: Optional[str]=None
    content_category: Optional[str]=None
    media_url: Optional[str]=None
    duration_seconds: Optional[Union[int, float]]=None
    thumbnail_url: Optional[str]=None
    description: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWellnessContentId(BaseModel):
    id: str = Field(..., max_length=100)
    content_title: Optional[str]=None
    content_type: Optional[str]=None
    content_category: Optional[str]=None
    media_url: Optional[str]=None
    duration_seconds: Optional[Union[int, float]]=None
    thumbnail_url: Optional[str]=None
    description: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostChatConversations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_title: Optional[str]=None
    messages_payload: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutChatConversationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    session_title: Optional[str]=None
    messages_payload: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostMoodEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    mood_score: Optional[Union[int, float]]=None
    mood_label: Optional[str]=None
    journal_note: Optional[str]=None
    logged_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMoodEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    mood_score: Optional[Union[int, float]]=None
    mood_label: Optional[str]=None
    journal_note: Optional[str]=None
    logged_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostOnboardingResponses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    stress_triggers: Optional[str]=None
    wellness_goals: Optional[str]=None
    content_preferences: Optional[str]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOnboardingResponsesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    stress_triggers: Optional[str]=None
    wellness_goals: Optional[str]=None
    content_preferences: Optional[str]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserActivities(BaseModel):
    user_id: Optional[Union[int, float]]=None
    content_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserActivitiesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    content_id: Optional[Union[int, float]]=None
    activity_type: Optional[str]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWellnessContentIdQueryParams(BaseModel):
    """Query parameter validation for get_wellness_content_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWellnessContentIdQueryParams(BaseModel):
    """Query parameter validation for delete_wellness_content_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetChatConversationsIdQueryParams(BaseModel):
    """Query parameter validation for get_chat_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteChatConversationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_chat_conversations_id"""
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


class GetMoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_mood_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_mood_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOnboardingResponsesIdQueryParams(BaseModel):
    """Query parameter validation for get_onboarding_responses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOnboardingResponsesIdQueryParams(BaseModel):
    """Query parameter validation for delete_onboarding_responses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
