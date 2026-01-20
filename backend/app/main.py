# backend/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# 1. Import all three of our routers
from .api import routes_extract, routes_summarize, routes_review

app = FastAPI(title="AI Academic Copilot API")

# Add CORS middleware to allow requests from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the AI Academic Copilot API!"}

# 2. Include all three routers in our main app
app.include_router(routes_extract.router)
app.include_router(routes_summarize.router)
app.include_router(routes_review.router)


#TO RUN RUN>>>>>>uvicorn app.main:app --reload

