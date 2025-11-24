from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 AutoML Assistant API Starting...")
    yield
    # Shutdown
    print("🛑 Shutting down...")

app = FastAPI(
    title="AutoML Assistant API",
    description="Automated Machine Learning Pipeline",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check
@app.get("/")
async def root():
    return {"status": "healthy", "message": "AutoML Assistant API"}

# Include routers
from app.routes import dataset, training, prediction, history
app.include_router(dataset.router, prefix="/api/dataset", tags=["Dataset"])
app.include_router(training.router, prefix="/api/training", tags=["Training"])
app.include_router(prediction.router, prefix="/api/prediction", tags=["Prediction"])
app.include_router(history.router, prefix="/api/history", tags=["History"])

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
