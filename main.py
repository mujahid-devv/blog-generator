from fastapi import FastAPI

app = FastAPI(title="Blog generator Application")


@app.get("/")
def read_root():
    return {"message": "Hello World from Blog-generator!"}
