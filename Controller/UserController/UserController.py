from datetime import datetime, timedelta
import traceback
import uuid

from passlib.hash import bcrypt
from pydantic import BaseModel, Field

from config import ConfigAPI, db
import Entities.entities as entity
from extensions import create_access_token
from .config_run import access_token_time, login_failed, register_sucessful


class LoginRequest(BaseModel):
    user: str
    password: str = Field(alias="pass")


class RegisterRequest(BaseModel):
    user_name: str = Field(alias="userName")
    password: str = Field(alias="passWord")
    full_name: str = Field(alias="fullName")


class UserController:
    @staticmethod
    def _hash_pass(raw_pass):
        try:
            return {"hash": bcrypt.using(rounds=12).hash(raw_pass), "error": None}
        except Exception:
            return {"hash": None, "error": traceback.format_exc()}

    @staticmethod
    def _verify_pass(raw_pass, hashed):
        try:
            return {"verified": bcrypt.verify(raw_pass, hashed), "error": None}
        except Exception:
            return {"verified": None, "error": traceback.format_exc()}

    @staticmethod
    def _check_exist_user(user_name):
        try:
            user = db.session.query(entity.User).filter(entity.User.Username == user_name).first()
            return {"data": user, "exists": user is not None, "error": None}
        except Exception:
            return {"data": None, "exists": False, "error": traceback.format_exc()}

    def login(self, data: LoginRequest):
        try:
            verified_user = self._check_exist_user(data.user)
            if not verified_user["exists"]:
                return {"Data": None, "Msg": login_failed, "Status": False}

            user = verified_user["data"]
            if not self._verify_pass(data.password, user.Password)["verified"]:
                return {"Data": None, "Msg": login_failed, "Status": False}

            role_id = uuid.UUID(user.RoleID[0])
            role = db.session.query(entity.Role).filter(entity.Role.ID == role_id).first()
            role_names = [role.RoleName] if role else []
            claims = {"uid": str(user.ID), "roles": role_names}
            access_token = create_access_token(
                identity=user.ID,
                additional_claims=claims,
                expires_delta=timedelta(minutes=access_token_time),
            )
            response_data = {
                "accessToken": access_token,
                "tokenType": ConfigAPI.token_type,
                "expires": access_token_time,
                "user": {"id": str(user.ID), "fullName": user.Fullname, "role": role_names},
            }
            return {"Data": response_data, "Msg": "", "Status": True}
        except Exception:
            return {"Data": None, "Msg": traceback.format_exc(), "Status": False}

    def register(self, data: RegisterRequest):
        try:
            if self._check_exist_user(data.user_name)["exists"]:
                return {"Data": None, "Msg": "User already exists.", "Status": False}

            password = self._hash_pass(data.password)
            if password["error"]:
                return {"Data": None, "Msg": password["error"], "Status": False}

            role_id = db.session.query(entity.Role.ID).filter(entity.Role.RoleName == "admin").scalar()
            if role_id is None:
                return {"Data": None, "Msg": "Admin role was not found.", "Status": False}

            insert_user = entity.User(
                ID=uuid.uuid4(),
                Username=data.user_name,
                Password=password["hash"],
                Fullname=data.full_name,
                RoleID=[str(role_id)],
                CreateAt=datetime.now(),
                Activate=True,
                Delete=False,
            )
            db.session.add(insert_user)
            db.session.commit()
            return {"Data": None, "Msg": register_sucessful, "Status": True}
        except Exception:
            db.session.rollback()
            return {"Data": None, "Msg": traceback.format_exc(), "Status": False}
