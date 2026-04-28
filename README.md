# 🏨 Hotel Security Monitor (v1.0.0)

A high-performance, real-time security dashboard designed for hotel environments. This system bridges ESP32 hardware with a FastAPI backend to provide instant alerts, video monitoring, and a persistent notification history through a modern, mobile-first web interface.

---

## 📋 Description

The Hotel Security Monitor operates in a low-power standby state and activates immediately upon detecting human movement in restricted or unsafe areas. Using WebSockets, it ensures near zero-latency communication, delivering instant, phone-style notifications to security personnel.

The system is designed to be:
- Beginner-friendly for developers
- Lightweight and efficient
- Scalable for real-world deployment

---

## ✨ Features

- Real-time WebSocket notifications (no refresh needed)
- Mobile-style toast alerts
- Persistent alert history with timestamps
- Away / Home mode switching
- Live video UI (MJPEG / WebRTC ready)
- Emergency floating action button (FAB)
- Cross-platform compatibility

---

## 📂 Project Architecture

| File | Role | Description |
|------|------|------------|
| main.py | Backend Engine | FastAPI server, WebSocket handling, API endpoints |
| index.html | Frontend Dashboard | UI built with HTML, CSS, JavaScript |
| simulator.py | Hardware Emulator | Simulates ESP32 alerts for testing |

---

## 🛠️ Installation

### 1. Create Virtual Environment

**Windows (PowerShell):**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Required Dependencies

With the virtual environment active, install the required production-ready library stack:

```bash
pip install fastapi "uvicorn[standard]" requests pydantic
```

---

## 🚀 Usage

### 1. Launch the Backend Server

Start the server using Uvicorn. This will host both the API and the web dashboard.

```bash
python main.py
```

The server will be live at:
http://localhost:8000/dashboard

---

### 2. Access the Dashboard

Open your preferred web browser and navigate to:

http://localhost:8000/dashboard

Ensure the status badge in the header shows **Online**.

---

### 3. Simulate a Hardware Alert

To test the notification system without physical hardware, open a second terminal window (with the virtual environment active) and run:

```bash
python simulator.py
```

---

### 4. Connect Physical Hardware

Configure your ESP32 or ESP32-CAM device to send an HTTP POST request to:

```
http://<YOUR_SERVER_IP>:8000/api/alert
```

Example JSON payload:
```json
{
  "device_id": "cam_01",
  "event": "motion_detected",
  "timestamp": "2026-04-26T12:00:00"
}
```

---

## ⚙️ Configuration

- Update server IP address for ESP32 connection
- Modify alert logic inside `main.py`
- Customize UI in `index.html`
- Adjust notification behavior via frontend JS

---

## 🤝 Contributing

1. Fork the Project
2. Create your Feature Branch:
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. Commit your Changes:
   ```bash
   git commit -m "Add some AmazingFeature"
   ```
4. Push to the Branch:
   ```bash
   git push origin feature/AmazingFeature
   ```
5. Open a Pull Request

---

## 📜 License

Distributed under the MIT License. See LICENSE for more information.

---

## 📧 Contact

Project Link:
https://github.com/yourusername/hotel-security-monitor
