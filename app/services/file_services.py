import uuid
from app.models.files import FileModel
from fastapi import HTTPException
from fastapi.responses import FileResponse
import os

async def upload_file_service(file, db):

    content = await file.read()

    unique_name = f"{uuid.uuid4()}_{file.filename}"

    with open(f"uploads/{unique_name}", "wb") as f:
        f.write(content)

    new_file = FileModel(...)

    db.add(new_file)
    db.commit()

    return {"message": "uploaded"}


async def get_file_service(db):
    
    files =  db.query(FileModel).all()
    result=[]
    for file in files:
        result.append({
            "id":file.id,
            "original_filename":file.original_filename,
            "size":file.size,
            "created_at":file.created_at
        })
    return result

async def download_file_service(id,db):
    file =  db.query(FileModel).filter(FileModel.id == id).first()
    
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(path=file.file_path,filename=file.original_filename)

async def delete_file_service(id,db):
    
    file = db.query(FileModel).filter(FileModel.id == id).first()
    
    if not file:
        raise HTTPException(status_code=404, detail="File not found")
    if(os.path.exists(file.file_path)):
      os.remove(file.file_path)
    db.delete(file)
    db.commit()