from fastapi import Depends,UploadFile,File,status,APIRouter
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.file_services import upload_file_service,get_file_service,download_file_service,delete_file_service


router = APIRouter(prefix="/files")


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    return await upload_file_service(file, db)

@router.get('/')
async def get_files(db:Session=Depends(get_db)):
    
    return await get_file_service(db)

@router.get('/{id}/download')
async def file_download(id:int, db:Session=Depends(get_db)):
    return await download_file_service(id,db)

@router.delete('/{id}/delete',status_code=status.HTTP_204_NO_CONTENT)
async def file_delete(id:int, db:Session=Depends(get_db)):
    return await delete_file_service(id,db)