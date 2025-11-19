import uvicorn
import os
from fastapi import FastAPI
from app.api import auth_routes
from app.database.db import Base, engine
from app.models.user import User

Base.metadata.create_all(bind=engine)


# FastAPI Application Instance
app = FastAPI(
    title="Auth Service",
    version="1.0.0",
    description="User Authentication and Token Management"
)

app.include_router(auth_routes.router, prefix="/auth", tags=["Authentication"])

@app.get('/')
def read_root():
    return {"message": "Auth Service Running"}

# Entry point
if __name__ == "__main__":
    ENV = os.getenv("ENVIRONMENT", "development")  # default to dev

    if ENV == "development":
        # Dev server: auto-reload, localhost only
        uvicorn.run("app.main:app", host="127.0.0.1", port=8001, reload=True)
    else:
        # Prod/UAT: no reload, bind to all interfaces
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0",
            port=int(os.getenv("PORT", 8000)),
            reload=False,
        )