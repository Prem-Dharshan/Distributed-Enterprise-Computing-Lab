from fastapi import FastAPI
import uvicorn
from library_service.app.database import Base, engine
from library_service.app.controllers import router

app = FastAPI(title="Library Book Service")

Base.metadata.create_all(bind=engine)

app.include_router(router, prefix="/library", tags=["books"])

if __name__ == "__main__":
    uvicorn.run("library_service.app.main:app", host="0.0.0.0", port=8020, reload=True)
