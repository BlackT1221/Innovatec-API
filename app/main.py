from fastapi import FastAPI
from app.api.v1 import evaluaciones, grupos, academico, evaluadores, plantillas
from app.db.session import engine
from app.models.domain import Base
from app.api.v1 import auth
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Evaluación de Proyectos CBA",
    description="Backend para la gestión y evaluación de proyectos formativos.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://innovatec-viii.netlify.app",
        "http://localhost:3000",
        "http://localhost:8080",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(academico.router, prefix="/api/v1")
app.include_router(grupos.router, prefix="/api/v1")
app.include_router(evaluadores.router, prefix="/api/v1")
app.include_router(plantillas.router, prefix="/api/v1")
app.include_router(evaluaciones.router, prefix="/api/v1")
app.include_router(auth.router, prefix="/api/v1")