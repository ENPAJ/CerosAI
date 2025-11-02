import time
import logging
from app.core.database import Base, engine, SessionLocal
from app.api.api_router import api_router
from app.api.routes import users, auth
from app.db import session
from app.models import user
from app.db.base import Base
from fastapi import FastAPI, Request, Depends
from sqlalchemy.orm import Session
from fastapi.responses import HTMLResponse

# Création automatique des tables
Base.metadata.create_all(bind=session.engine)

# Configuration du logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

# Création automatique des tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ceros AI - Backend", version="0.1.0")

app.include_router(api_router, prefix="/api")

# Inclusion des routes utilisateurs
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])

# Dépendance DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ Middleware de logging
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = (time.time() - start_time) * 1000
    logger.info(f"{request.method} {request.url.path} - {response.status_code} ({duration:.2f} ms)")
    return response


# Page d'accueil (racine /)
@app.get("/", response_class=HTMLResponse)
def read_root():
    return """
    <html>
        <head>
            <title>Ceros AI API</title>
        </head>
        <body style="font-family: Arial; text-align: center; margin-top: 80px;">
            <h1>🚀 Bienvenue sur l'API Ceros AI</h1>
            <p>Utilise <a href="/docs">/docs</a> pour explorer les endpoints FastAPI interactifs.</p>
        </body>
    </html>
    """

# ✅ Route de santé
@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        # Petit test DB
        db.execute("SELECT 1")
        db_status = "connected"
    except Exception:
        db_status = "disconnected"

    return {
        "status": "ok",
        "database": db_status
    }


# ✅ Route d'information
@app.get("/info")
def info():
    return {
        "app_name": "Ceros AI Backend",
        "version": "0.1.0",
        "description": "API FastAPI pour la gestion intelligente des restaurants & boulangeries 🍞",
        "docs_url": "/docs",
        "author": "Ceros AI Team"
    }
