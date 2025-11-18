from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.core.database import Base, engine
from app.models import user, credentials
from app.routes.users import router as user_router
from app.routes import auth_routes
from app.routed import vault

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user_router)

app.include_router(auth_routes.router)
app.include_router(vault.router)
@app.get("/", response_class = HTMLResponse)

async def home():
	return "<h1>Password Manager is running!<h1>"
