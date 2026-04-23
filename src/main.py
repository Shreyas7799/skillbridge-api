from fastapi import FastAPI
from src.db import Base, engine
from src.routes import institutions
from src.routes import auth, batches, sessions, attendance, monitoring

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(batches.router)
app.include_router(sessions.router)
app.include_router(attendance.router)
app.include_router(monitoring.router)

app.include_router(institutions.router)