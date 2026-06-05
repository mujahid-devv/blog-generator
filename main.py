from fastapi import FastAPI
from router.agent import app as agent_router    
app = FastAPI(title="Blog generator Application")
app.include_router(agent_router, prefix="/agent")

@app.get("/")
def read_root():
    return {"message": "Blog-generator is running"}
