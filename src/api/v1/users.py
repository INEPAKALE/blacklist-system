from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.responses import JSONResponse
from services.user_check import check_user
from services.del_user import del_user
from database.sessions import get_db
from database.schemas.schema import UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/{id}", response_model=UserResponse)
async def get_user(id: int, session: AsyncSession = Depends(get_db)):
    get_user = await check_user(session, id)

    if get_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="user not found"
        )

    return get_user


@router.delete("/{id}")
async def delete_user(id: int, session: AsyncSession = Depends(get_db)):
    remove_user = await del_user(session, id)

    if remove_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="user not found"
        )

    return JSONResponse({"message": "the user was deleted", "id": id})


