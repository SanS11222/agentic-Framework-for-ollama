from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from Hyppocampus_Remote import Hyppocampus, End_Chat_Summarize
from fastapi.responses import StreamingResponse

app = FastAPI(title="Backend API", version="1.0.0")

# Define expected JSON body structure using Pydantic
class ChatRequest(BaseModel):
    user_input: str

@app.get("/health")
def health_check():
    return {"status": "online"}

@app.post("/chat")
def chat_endpoint(req: ChatRequest):
    try:
        # Hyppocampus is now a generator function, which StreamingResponse handles natively
        return StreamingResponse(Hyppocampus(req.user_input), media_type="text/plain")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# New Endpoint to explicitly summarize and clear session history
@app.post("/end-session")
def end_session_endpoint():
    try:
        End_Chat_Summarize()
        return {"status": "success", "message": "Session summarized and memory updated successfully."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))