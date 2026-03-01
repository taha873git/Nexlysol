import os
import textwrap

base_dir = "c:/Users/LENOVO/Desktop/nexlysol/services/erp-service"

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
        from app.api.v1.erp import router as erp_router

        api_router = APIRouter()
        api_router.include_router(erp_router)
    """),
    "app/api/v1/erp.py": textwrap.dedent("""\
        from fastapi import APIRouter

        router = APIRouter()

        @router.get("/companies")
        def list_companies():
            return {"data": []}

        @router.get("/users")
        def list_users():
            return {"data": []}
    """),
    "app/core/__init__.py": "",
    "app/core/config.py": textwrap.dedent("""\
        from pydantic_settings import BaseSettings

        class Settings(BaseSettings):
            PROJECT_NAME: str = "ERP Service"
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
        # ERP Service
        
        Placeholder for ERP service logic.
        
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

print("erp-service scaffold hardened")
