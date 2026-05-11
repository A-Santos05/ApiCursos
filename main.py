from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="API Cursos Online")

app.include_router(router)
