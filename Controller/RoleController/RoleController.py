from datetime import datetime
import traceback
import uuid

from pydantic import BaseModel, Field

from config import db
import Entities.entities as entity


class CreateRoleRequest(BaseModel):
    role_name: str = Field(alias="roleName")


class RoleController:
    def create(self, data: CreateRoleRequest):
        try:
            role = entity.Role(
                ID=uuid.uuid4(),
                RoleName=data.role_name,
                CreateAt=datetime.now(),
                Active=True,
            )
            db.session.add(role)
            db.session.commit()
            return {"Data": None, "Msg": "", "Status": True}
        except Exception:
            db.session.rollback()
            return {"Data": None, "Msg": traceback.format_exc(), "Status": False}
