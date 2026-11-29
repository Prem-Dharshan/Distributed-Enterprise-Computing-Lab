from fastapi import FastAPI
import uvicorn
from auth_service.app import models
from auth_service.app.database import engine
from auth_service.app.controllers import router

app = FastAPI(title="Auth Service", version="1.0.0")

models.Base.metadata.create_all(bind=engine)

app.include_router(router, prefix="/auth", tags=["auth"])

if __name__ == '__main__':
    uvicorn.run("auth_service.app.main:app", host="0.0.0.0", port=8010, reload=True)
