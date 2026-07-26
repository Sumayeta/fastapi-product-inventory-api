from fastapi import FastAPI
from database import engine
import database_models
from routers.product import router




app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

app.include_router(router)