from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.models import base  
# Routers REST comentados, bueno
from app import chatbot
from app.export_db import export_to_excel
from app.graphql import graphql_app

app = FastAPI()

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:8000",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    Base.metadata.create_all(bind=engine)
    print("Las tablas han sido creadas exitosamente.")
    export_to_excel()  # Hazlo async si es necesario

@app.get("/")
def read_root():
    return {"message": "¡Hola Mundo! El backend está funcionando."}

# GRAPHQL
app.include_router(graphql_app, prefix="/graphql")