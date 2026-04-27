from fastapi import FastAPI
from routes.route import rout 
import schema
from models import models
from database.connection import engine
from agent import agent_invoke

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

@app.post("/chat", response_model=schema.ChatResponse)
def chat(request: schema.ChatRequest):
    return agent_invoke(request.user)

app.include_router(rout)
