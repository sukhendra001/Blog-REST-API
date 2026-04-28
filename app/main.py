from fastapi import FastAPI
from app.database import engine, Base
from app.routers import auth, posts, categories

# Create all tables automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blog REST API")

# Register routes
app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(categories.router)

@app.get("/")
def home():
    return {"message": "Blog API is running"}
