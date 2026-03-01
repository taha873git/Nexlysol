import os
import textwrap

base_dir = "c:/Users/LENOVO/Desktop/nexlysol/services/provisioning-service"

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
        from app.api.v1.provisioning import router as provisioning_router

        api_router = APIRouter()
        api_router.include_router(provisioning_router)
    """),
    "app/api/v1/provisioning.py": textwrap.dedent("""\
        from fastapi import APIRouter
        from pydantic import BaseModel

        router = APIRouter()

        class ProvisionRequest(BaseModel):
            description: str = "provision request stub"

        @router.post("/provision")
        def provision(request: ProvisionRequest):
            return {
                "job_id": "prov_stub",
                "status": "queued"
            }

        @router.get("/status/{job_id}")
        def provision_status(job_id: str):
            return {
                "job_id": job_id,
                "status": "stub"
            }
    """),
    "app/core/__init__.py": "",
    "app/core/config.py": textwrap.dedent("""\
        from pydantic_settings import BaseSettings

        class Settings(BaseSettings):
            PROJECT_NAME: str = "Provisioning Service"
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
        # Provisioning Service
        
        Placeholder for provisioning service logic.
        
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

print("provisioning-service scaffold hardened")
