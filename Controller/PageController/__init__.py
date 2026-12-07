from fastapi import APIRouter

from .PageController import PageController


router = APIRouter(tags=["pages"])
controller = PageController()

router.add_api_route("/getall", controller.get_all_pages, methods=["GET"])
router.add_api_route("/insert", controller.insert_page, methods=["POST"])
router.add_api_route("/update", controller.update_page, methods=["PUT"])
router.add_api_route("/delete", controller.delete_page, methods=["DELETE"])
router.add_api_route("/check", controller.check_api, methods=["GET"])
