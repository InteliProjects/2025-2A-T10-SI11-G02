from fastapi import APIRouter
from services.conn import Conn
from fastapi import Query

router = APIRouter()

@router.get("/arts")
async def get_arts(page: int = Query(1, ge=1), page_size: int = Query(10, ge=1, le=100)):
    conn = Conn()
    offset = (page - 1) * page_size
    result = conn.run_query(
        "SELECT * FROM arts LIMIT %s OFFSET %s", (page_size, offset)
    )
    if result is not None:
        return {"page": page, "page_size": page_size, "arts": result}
    return {"message": "No arts found or query failed"}

@router.get("/arts/{id}")
async def get_art(id: int):
    conn = Conn()
    result = conn.run_query("SELECT * FROM arts WHERE NR_ART = %s LIMIT 1", (id,))
    if result:
        return {"art": result[0]}
    return {"message": "Art not found or query failed"}
