import os
import textwrap

base_dir = "c:/Users/LENOVO/Desktop/nexlysol/services/automation-service"

directories = [
    "app/api/v1",
    "app/core"
]

files = {
    "app/main.py": textwrap.dedent("""\
        from fastapi import FastAPI
        from app.api.v1.router import api_router
        from app.core.config import settings

        app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

        @app.get("/health")
        def health_check():
            return {"ok": True}

        app.include_router(api_router, prefix="/v1")
    """),
    "app/api/__init__.py": "",
    "app/api/v1/__init__.py": "",
    "app/api/v1/router.py": textwrap.dedent("""\
        from fastapi import APIRouter
        from app.api.v1.automation import router as automation_router

        api_router = APIRouter()
        api_router.include_router(automation_router)
    """),
    "app/api/v1/automation.py": textwrap.dedent("""\
        from fastapi import APIRouter
        from pydantic import BaseModel

        router = APIRouter()

        class TriggerRequest(BaseModel):
            description: str = "automation trigger stub"

        @router.post("/trigger")
        def trigger_automation(request: TriggerRequest):
            return {
                "automation_id": "auto_stub",
                "status": "accepted"
            }

        @router.get("/status/{automation_id}")
        def automation_status(automation_id: str):
            return {
                "automation_id": automation_id,
                "status": "stub"
            }
    """),
    "app/core/__init__.py": "",
    "app/core/config.py": textwrap.dedent("""\
        from pydantic_settings import BaseSettings

        class Settings(BaseSettings):
            PROJECT_NAME: str = "Automation Service"
            VERSION: str = "1.0.0"

        settings = Settings()
    """),
    "requirements.txt": textwrap.dedent("""\
        fastapi
        uvicorn[standard]
        pydantic
        pydantic-settings
    """),
    "Dockerfile": textwrap.dedent("""\
        FROM python:3.11-slim

        WORKDIR /app

        COPY requirements.txt .
        RUN pip install --no-cache-dir -r requirements.txt

        COPY . .

        CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
    """),
    "README.md": textwrap.dedent("""\
        # Automation Service
        
        Placeholder for automation service logic.
        
        ## How to run locally
        ```bash
        pip install -r requirements.txt
        uvicorn app.main:app --reload
        ```
    """)
}

for d in directories:
    os.makedirs(os.path.join(base_dir, d), exist_ok=True)

for f, content in files.items():
    with open(os.path.join(base_dir, f), "w", encoding="utf-8") as file:
        file.write(content)

print("automation-service scaffold hardened")
