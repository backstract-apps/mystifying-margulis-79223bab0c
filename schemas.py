from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Subjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSubjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StudySessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    subject_id: Optional[Union[int, float]]=None
    scheduled_start_dt: Optional[Any]=None
    duration_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadStudySessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    subject_id: Optional[Union[int, float]]=None
    scheduled_start_dt: Optional[Any]=None
    duration_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    subject_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    subject_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[Any]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Exams(BaseModel):
    subject_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    exam_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadExams(BaseModel):
    subject_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    exam_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudySessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    subject_id: Optional[Union[int, float]]=None
    scheduled_start_dt: Optional[str]=None
    duration_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudySessionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    subject_id: Optional[Union[int, float]]=None
    scheduled_start_dt: Optional[str]=None
    duration_minutes: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostExams(BaseModel):
    subject_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    exam_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutExamsId(BaseModel):
    id: Union[int, float] = Field(...)
    subject_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    exam_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubjects(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubjectsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    subject_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Union[int, float] = Field(...)
    subject_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    due_date_dt: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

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


class GetStudySessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_study_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudySessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_study_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetExamsIdQueryParams(BaseModel):
    """Query parameter validation for get_exams_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExamsIdQueryParams(BaseModel):
    """Query parameter validation for delete_exams_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_subjects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_subjects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
