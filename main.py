from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/test")
def test():
    return {"test": "ok"}

@app.get("/")
def serve_frontend():
    with open("frontend.html", "r") as f:
        content = f.read()
    return HTMLResponse(content)

@app.post("/generate-app")
def generate_app(request: dict):
    return {
        "overview": "Test overview",
        "tech_stack": {"frontend": "React", "backend": "Node.js"},
        "folder_structure": "src/components/",
        "frontend_code": {"App.js": "// code"},
        "backend_code": {"server.js": "// code"},
        "database_schema": "schema",
        "auth_flow": "auth",
        "deployment_guide": "guide"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8004)