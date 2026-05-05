from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.core.config import settings
from app.core.ai import init_dspy
from app.models.models import ConversationEvaluation
from app.api.endpoints import router as evaluation_router

app = FastAPI(title=settings.PROJECT_NAME)

@app.on_event("startup")
async def start_database():
    # Initialize global AI settings
    init_dspy()
    
    client = AsyncIOMotorClient(settings.MONGODB_URI)
    
    # Workaround for Beanie 2.1.0 + Motor 3.7 issue where append_metadata is intercepted
    # as a database name instead of a method, leading to "MotorDatabase object is not callable"
    client.append_metadata = lambda *args, **kwargs: None
    
    await init_beanie(database=client[settings.DATABASE_NAME], document_models=[ConversationEvaluation])

app.include_router(evaluation_router, tags=["evaluation"])

@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME}"}
