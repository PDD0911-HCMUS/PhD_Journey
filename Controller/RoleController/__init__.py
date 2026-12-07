from fastapi import APIRouter

from .RoleController import RoleController


router = APIRouter(tags=["roles"])
controller = RoleController()

router.add_api_route("/create", controller.create, methods=["POST"])
