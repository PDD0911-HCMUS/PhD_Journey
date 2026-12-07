from fastapi import APIRouter

from .UserController import UserController


router = APIRouter(tags=["users"])
controller = UserController()

router.add_api_route("/register", controller.register, methods=["POST"])
router.add_api_route("/login", controller.login, methods=["POST"])
