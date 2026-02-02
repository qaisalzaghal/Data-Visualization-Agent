from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.staticfiles import StaticFiles
import shutil
import os
from agent import DataAgent

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

active_agents = {}

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...) 
):
    """
    Endpoint لرفع ملف CSV
    """
    try:
        upload_dir = "static/uploads"
        os.makedirs(upload_dir, exist_ok=True)
        file_path = f"{upload_dir}/{file.filename}"
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        session_id = file.filename
        
        
        agent_instance = DataAgent(csv_path=file_path) 
        
        active_agents[session_id] = agent_instance

        return {
            "message": "File uploaded and Agent ready",
            "session_id": session_id,
            "columns": list(agent_instance.df.columns)
        }

    except ValueError as ve:
        raise HTTPException(status_code=500, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat")
async def chat(
    query: str = Form(...), 
    session_id: str = Form(...)
):
    if session_id not in active_agents:
        raise HTTPException(status_code=404, detail="Session not found.")
    
    agent = active_agents[session_id]
    response = agent.ask(query)
    return response