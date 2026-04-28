from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List
import uvicorn
import pathlib
import webbrowser
from threading import Timer

app = FastAPI(title="Hotel Security Monitor API")

# ==========================================
# 1. STATE MANAGEMENT & MODELS
# ==========================================

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

class DeviceAlert(BaseModel):
    device_id: str
    alert_type: str
    message: str

system_mode = "Away"

# ==========================================
# 2. REST API ENDPOINTS
# ==========================================

@app.get("/")
def read_root():
    return {"status": "Backend is running smoothly!"}

@app.get("/dashboard", response_class=HTMLResponse)
async def get_dashboard():
    html_path = pathlib.Path("index.html")

    if not html_path.exists():
        return HTMLResponse(
            content="<h1>index.html not found</h1><p>Please place index.html in the same folder as this Python file.</p>",
            status_code=404
        )

    html_content = html_path.read_text(encoding="utf-8")
    return HTMLResponse(content=html_content)

@app.post("/api/alert")
async def trigger_alert(alert: DeviceAlert):
    if system_mode == "Away":
        alert_message = f"URGENT: {alert.message} (Device: {alert.device_id})"
        await manager.broadcast(alert_message)
        return {"status": "Alert sent to dashboard"}

    return {"status": "Alert ignored (Home Mode active)"}

@app.post("/api/mode")
def set_mode(mode: str):
    global system_mode

    if mode in ["Home", "Away"]:
        system_mode = mode
        return {"status": f"Mode changed to {system_mode}"}

    return {"error": "Invalid mode. Use Home or Away."}

# ==========================================
# 3. WEBSOCKET ENDPOINT
# ==========================================

@app.websocket("/ws/alerts")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)

    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

# ==========================================
# Run the server
# ==========================================

if __name__ == "__main__":
    def open_browser():
        webbrowser.open_new("http://localhost:8000/dashboard")

    Timer(1.5, open_browser).start()

    uvicorn.run(app, host="0.0.0.0", port=8000)