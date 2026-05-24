from fastapi import FastAPI
from app.database import Base,engine
from app.routes.files import router
app=FastAPI()

Base.metadata.create_all(bind=engine)

@app.get('/')
def health():
    return {"message":"app is healthy"}

app.include_router(router)

    
    