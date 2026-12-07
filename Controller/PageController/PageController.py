import traceback

from config import db
import Entities.entities as entity
from Entities.schemas.pages_schema import PagesSchema


class PageController:
    def get_all_pages(self):
        try:
            page = entity.Pages
            data = db.session.query(
                page.ID,
                page.PageName,
                page.PageURL,
                page.PageLogo,
                page.Activate,
            ).where(page.Delete == False).all()  # noqa: E712
            return {"Data": PagesSchema(many=True).dump(data), "Status": True, "Msg": "Succesfull"}
        except Exception:
            return {"Data": None, "Msg": traceback.format_exc(), "Status": False}

    def update_page(self):
        return {"Data": None, "Status": False, "Msg": "Not implemented"}

    def insert_page(self):
        return {"Data": None, "Status": False, "Msg": "Not implemented"}

    def delete_page(self):
        return {"Data": None, "Status": False, "Msg": "Not implemented"}

    def check_api(self):
        return {"Data": None, "Status": False, "Msg": "Done"}
