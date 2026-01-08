from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/permissions")
def permissions(role: str):
    if role != "admin":
        raise HTTPException(status_code=403)
    return ["view_documents", "view_reports", "view_employees"]
