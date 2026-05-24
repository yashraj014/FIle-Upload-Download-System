from sqlalchemy import Column,Integer,String,DateTime
from datetime import datetime
from app.database import Base



class FileModel(Base):
    __tablename__="files"
    
    id=Column(Integer,primary_key=True,index=True)
    original_filename = Column(String)
    stored_filename = Column(String)
    file_path= Column(String)
    content_type = Column(String)
    size = Column(Integer)
    created_at =Column(DateTime,default=datetime.utcnow)