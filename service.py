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
    id: Union[int, float] = raw_data.id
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


async def get_study_sessions(request: Request, db: Session):

    query = db.query(models.StudySessions)

    study_sessions_all = query.all()
    study_sessions_all = (
        [new_data.to_dict() for new_data in study_sessions_all]
        if study_sessions_all
        else study_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_sessions_all": study_sessions_all},
    }
    return res


async def get_study_sessions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.StudySessions)
    query = query.filter(and_(models.StudySessions.id == id))

    study_sessions_one = query.first()

    study_sessions_one = (
        (
            study_sessions_one.to_dict()
            if hasattr(study_sessions_one, "to_dict")
            else vars(study_sessions_one)
        )
        if study_sessions_one
        else study_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_sessions_one": study_sessions_one},
    }
    return res


async def post_study_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostStudySessions,
):
    user_id: Union[int, float] = raw_data.user_id
    subject_id: Union[int, float] = raw_data.subject_id
    scheduled_start_dt: str = convert_to_datetime(raw_data.scheduled_start_dt)
    duration_minutes: Union[int, float] = raw_data.duration_minutes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "subject_id": subject_id,
        "created_at_dt": created_at_dt,
        "duration_minutes": duration_minutes,
        "scheduled_start_dt": scheduled_start_dt,
    }
    new_study_sessions = models.StudySessions(**record_to_be_added)
    db.add(new_study_sessions)
    db.commit()
    db.refresh(new_study_sessions)
    study_sessions_inserted_record = new_study_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_sessions_inserted_record": study_sessions_inserted_record},
    }
    return res


async def put_study_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStudySessionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    subject_id: Union[int, float] = raw_data.subject_id
    scheduled_start_dt: str = convert_to_datetime(raw_data.scheduled_start_dt)
    duration_minutes: Union[int, float] = raw_data.duration_minutes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.StudySessions)
    query = query.filter(and_(models.StudySessions.id == id))
    study_sessions_edited_record = query.first()

    if study_sessions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "subject_id": subject_id,
            "created_at_dt": created_at_dt,
            "duration_minutes": duration_minutes,
            "scheduled_start_dt": scheduled_start_dt,
        }.items():
            setattr(study_sessions_edited_record, key, value)

        db.commit()

        db.refresh(study_sessions_edited_record)

        study_sessions_edited_record = (
            study_sessions_edited_record.to_dict()
            if hasattr(study_sessions_edited_record, "to_dict")
            else vars(study_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_sessions_edited_record": study_sessions_edited_record},
    }
    return res


async def delete_study_sessions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.StudySessions)
    query = query.filter(and_(models.StudySessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        study_sessions_deleted = record_to_delete.to_dict()
    else:
        study_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"study_sessions_deleted": study_sessions_deleted},
    }
    return res


async def get_exams(request: Request, db: Session):

    query = db.query(models.Exams)

    exams_all = query.all()
    exams_all = (
        [new_data.to_dict() for new_data in exams_all] if exams_all else exams_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exams_all": exams_all},
    }
    return res


async def get_exams_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Exams)
    query = query.filter(and_(models.Exams.id == id))

    exams_one = query.first()

    exams_one = (
        (exams_one.to_dict() if hasattr(exams_one, "to_dict") else vars(exams_one))
        if exams_one
        else exams_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exams_one": exams_one},
    }
    return res


async def post_exams(
    request: Request,
    db: Session,
    raw_data: schemas.PostExams,
):
    subject_id: Union[int, float] = raw_data.subject_id
    title: str = raw_data.title
    exam_date_dt: str = convert_to_datetime(raw_data.exam_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "subject_id": subject_id,
        "exam_date_dt": exam_date_dt,
        "created_at_dt": created_at_dt,
    }
    new_exams = models.Exams(**record_to_be_added)
    db.add(new_exams)
    db.commit()
    db.refresh(new_exams)
    exams_inserted_record = new_exams.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exams_inserted_record": exams_inserted_record},
    }
    return res


async def put_exams_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutExamsId,
):
    id: Union[int, float] = raw_data.id
    subject_id: Union[int, float] = raw_data.subject_id
    title: str = raw_data.title
    exam_date_dt: str = convert_to_datetime(raw_data.exam_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Exams)
    query = query.filter(and_(models.Exams.id == id))
    exams_edited_record = query.first()

    if exams_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "subject_id": subject_id,
            "exam_date_dt": exam_date_dt,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(exams_edited_record, key, value)

        db.commit()

        db.refresh(exams_edited_record)

        exams_edited_record = (
            exams_edited_record.to_dict()
            if hasattr(exams_edited_record, "to_dict")
            else vars(exams_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exams_edited_record": exams_edited_record},
    }
    return res


async def delete_exams_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Exams)
    query = query.filter(and_(models.Exams.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        exams_deleted = record_to_delete.to_dict()
    else:
        exams_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exams_deleted": exams_deleted},
    }
    return res


async def get_subjects(request: Request, db: Session):

    query = db.query(models.Subjects)

    subjects_all = query.all()
    subjects_all = (
        [new_data.to_dict() for new_data in subjects_all]
        if subjects_all
        else subjects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subjects_all": subjects_all},
    }
    return res


async def get_subjects_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Subjects)
    query = query.filter(and_(models.Subjects.id == id))

    subjects_one = query.first()

    subjects_one = (
        (
            subjects_one.to_dict()
            if hasattr(subjects_one, "to_dict")
            else vars(subjects_one)
        )
        if subjects_one
        else subjects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subjects_one": subjects_one},
    }
    return res


async def post_subjects(
    request: Request,
    db: Session,
    raw_data: schemas.PostSubjects,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    color_hex: str = raw_data.color_hex
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "color_hex": color_hex,
        "created_at_dt": created_at_dt,
    }
    new_subjects = models.Subjects(**record_to_be_added)
    db.add(new_subjects)
    db.commit()
    db.refresh(new_subjects)
    subjects_inserted_record = new_subjects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subjects_inserted_record": subjects_inserted_record},
    }
    return res


async def put_subjects_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSubjectsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    color_hex: str = raw_data.color_hex
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Subjects)
    query = query.filter(and_(models.Subjects.id == id))
    subjects_edited_record = query.first()

    if subjects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "color_hex": color_hex,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(subjects_edited_record, key, value)

        db.commit()

        db.refresh(subjects_edited_record)

        subjects_edited_record = (
            subjects_edited_record.to_dict()
            if hasattr(subjects_edited_record, "to_dict")
            else vars(subjects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subjects_edited_record": subjects_edited_record},
    }
    return res


async def get_tasks(request: Request, db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_tasks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def post_tasks(
    request: Request,
    db: Session,
    raw_data: schemas.PostTasks,
):
    subject_id: Union[int, float] = raw_data.subject_id
    title: str = raw_data.title
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    is_completed: Union[int, float] = raw_data.is_completed
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "subject_id": subject_id,
        "due_date_dt": due_date_dt,
        "is_completed": is_completed,
        "created_at_dt": created_at_dt,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_tasks_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTasksId,
):
    id: Union[int, float] = raw_data.id
    subject_id: Union[int, float] = raw_data.subject_id
    title: str = raw_data.title
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)
    is_completed: Union[int, float] = raw_data.is_completed
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "subject_id": subject_id,
            "due_date_dt": due_date_dt,
            "is_completed": is_completed,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()

        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def delete_subjects_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Subjects)
    query = query.filter(and_(models.Subjects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subjects_deleted = record_to_delete.to_dict()
    else:
        subjects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subjects_deleted": subjects_deleted},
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
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJsb3N0a2luZ3owOTA5QGdtYWlsLmNvbSIsICJ1c2VyX2lkIjogIjgwYWZlOTdhNzZiODQ4NGY4OGQxNmIxOGI2ZDE0OWE2IiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMTQiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogIlVqd2FsIiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc5MTE3NjA1LCAiZXhwaXJ5X3RpbWUiOiAxNzc5MTE3NjA1fUVcq6IWPkWGdN8OmOV5Qf-J9_Li9M65-RA9DK98-vSG3HEcT2H-MkJ5wCKtKTR63YK3PZfVzgmpubCkYJUySgs",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_2d14370d128e4b7185dd6e3d338e2ccd",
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

    secret_key = """B1akiKTd6V25-hzBrqWMPZqdgR1w-FcToYLoO1h_iKs="""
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

    secret_key = """B1akiKTd6V25-hzBrqWMPZqdgR1w-FcToYLoO1h_iKs="""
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


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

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
            """B1akiKTd6V25-hzBrqWMPZqdgR1w-FcToYLoO1h_iKs=""",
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
