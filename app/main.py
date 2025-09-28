from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.models import base  # Importa los modelos para que SQLAlchemy los conozca
from app.routers.area import router as area_router
from app.routers.oficina import router as oficina_router
from app.routers.empleado import router as empleado_router
from app.routers.salon import router as salon_router
from app.routers.reporte import router as reporte_router
from app import chatbot
from app.export_db import export_to_excel

# Crea la aplicación FastAPI
app = FastAPI()

origins = [
    "http://localhost:5173",  # La URL de tu frontend
    "http://127.0.0.1:5173",
    "http://127.0.0.1:8000",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite los orígenes definidos
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Permite todos los encabezados
)
#Exporta la BD a archivo excel
@app.on_event("startup")
async def startup_event():
    export_to_excel()

# Crea las tablas en la base de datos si no existen
@app.on_event("startup")
def startup_event():
    Base.metadata.create_all(bind=engine)
    print("Las tablas han sido creadas exitosamente.")

# Define tu primer endpoint de prueba
@app.get("/")
def read_root():
    return {"message": "¡Hola Mundo! El backend está funcionando."}

# Chatbot
app.include_router(chatbot.router, prefix="/chatbot")

app.include_router(area_router)
app.include_router(oficina_router)
app.include_router(empleado_router)
app.include_router(salon_router)
app.include_router(reporte_router)
# Nota: Los routers para las operaciones CRUD irán aquí o en archivos separados.
# Ejemplo:
# from routers import ...
# app.include_router(...)
