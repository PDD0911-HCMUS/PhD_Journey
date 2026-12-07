import psycopg2
from fastapi import APIRouter

import config as args


router = APIRouter(tags=["utilities"])


@router.get("/checkdb")
def check_db_connection():
    conn = None
    try:
        conn = psycopg2.connect(args.ConfigDB.SQLALCHEMY_DATABASE_URI)
        with conn.cursor() as cursor:
            cursor.execute("SELECT version();")
            record = cursor.fetchone()
        return {
            "Data": True,
            "Msg": f"Connected to the database. You are connected to - {record}",
            "Status": True,
        }
    except Exception as exc:
        return {
            "Data": False,
            "Msg": f"Connect to the database failed. Error: {exc}",
            "Status": False,
        }
    finally:
        if conn is not None:
            conn.close()
