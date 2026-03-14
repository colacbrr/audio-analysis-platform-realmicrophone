# Audio Analysis Platform

This project was built as an end-to-end real-time audio analysis system for capturing microphone data on an ESP32, streaming it through a FastAPI backend, and visualizing the results in a browser dashboard. It was created by Cristian-Adrian Colacel and Cristi Miloiu as a practical systems project combining embedded programming, backend communication, and frontend signal visualization.

Real-time audio acquisition and visualization platform built around an ESP32 sensor node, a FastAPI backend, and a React dashboard. The system streams microphone-derived measurements over WebSockets, exposes health and metadata endpoints, and renders waveform, spectrogram, band, and signal-quality views in the browser.

## What It Does

- captures live audio-derived metrics from an ESP32
- computes FFT bands and basic filter outputs on-device
- streams data to a FastAPI backend over WebSockets
- broadcasts the latest measurements to one or more dashboards
- visualizes waveforms, frequency bands, spectrogram data, and signal-quality metrics
- exposes API and health endpoints for local development and demos

## Architecture

```text
ESP32 + microphone
  -> on-device sampling, FFT, filtering
  -> WebSocket stream to FastAPI backend
  -> broadcast to React dashboard clients
  -> real-time charts, status panels, metrics cards
```

## Repository Layout

```text
audio-analysis-platform/
├── arduino/
│   └── microphone_websocket.ino
├── server/
│   ├── app.py
│   ├── routes/
│   ├── services/
│   ├── models/
│   ├── middleware/
│   └── tests/
├── client/
│   ├── src/components/
│   ├── src/hooks/
│   └── src/services/
├── images/
├── docker-compose.yml
├── Dockerfile.backend
└── Dockerfile.frontend
```

## Screens and Assets

![Hardware Setup](images/breadboard.jpeg)
![Backend Swagger UI](images/backend-swagger.png)
![Frontend Dashboard](images/frontend-dashboard.png)
![Frontend Dashboard 2](images/frontend-dashboard-2.png)

## Backend

Framework: FastAPI

Key capabilities:
- `/api/*` REST endpoints for health and metadata
- `/ws` endpoint for device ingestion
- `/ws-dashboard` endpoint for frontend subscribers
- request logging middleware
- connection lifecycle management

Local run:

```bash
cd server
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

Open:
- `http://localhost:8000/docs`
- `http://localhost:8000/api/health`

## Frontend

Framework: React + TypeScript + Vite

Current dashboard components:
- waveform charts
- spectrogram chart
- frequency band view
- filter controls
- signal quality cards
- connection status bar
- data table / measurement log

Local run:

```bash
cd client
npm install
npm run dev
```

Default local URL:
- `http://localhost:5173`

## ESP32 Firmware

Implemented behavior:
- audio sampling at 16 kHz
- FFT on 128 samples
- 9 frequency bands
- low-pass, high-pass, and band-pass filtering
- derived metrics such as SNR, MSE, and PSNR
- WebSocket transmission to the backend

To use it:
1. Open `arduino/microphone_websocket.ino` in Arduino IDE.
2. Install required libraries such as `WebSocketsClient`.
3. Configure Wi-Fi credentials and backend host placeholders in the firmware.
4. Flash the ESP32 and start the backend/dashboard locally.

Important:
- the committed firmware now uses placeholders instead of real credentials
- for local development, `WS_HOST` should usually be the LAN IP of the machine running FastAPI

## Data Contract

The streamed payloads include fields such as:
- `volume`
- `volumeFiltered`
- `peakToPeak`
- `bands`
- `bandsFiltered`
- `snrRaw`
- `snrFiltered`
- `mse`
- `psnr`
- `min`
- `max`
- `avg`

## Docker

To run the frontend and backend together:

```bash
docker-compose up --build
```

Expected local endpoints:
- frontend: `http://localhost:3000`
- backend docs: `http://localhost:8000/docs`
- device WebSocket: `ws://localhost:8000/ws`
- dashboard WebSocket: `ws://localhost:8000/ws-dashboard`

## Tech Stack

- ESP32
- FastAPI
- WebSockets
- React
- TypeScript
- Tailwind CSS
- Docker

## Environment Variables

Frontend environment variables can be used for deployment or custom local routing:

```env
VITE_WS_URL=ws://localhost:8000/ws-dashboard
VITE_API_URL=http://localhost:8000
VITE_API_URL_FASTAPI=https://your-fastapi-host
```

## Performance Characteristics

- sample rate: 16 kHz
- FFT resolution: 128 samples
- frequency range: 0-8 kHz
- frequency bands: 9
- send interval: 350 ms in the current firmware configuration

## Troubleshooting

### ESP32 does not connect

- verify Wi-Fi credentials in the firmware
- verify `WS_HOST`, `WS_PORT`, and `WS_PATH`
- make sure the backend is reachable from the ESP32 network

### Frontend does not receive data

- check browser console WebSocket errors
- confirm the backend is running and `/ws-dashboard` is reachable
- confirm the ESP32 is sending `source: "esp32"` payloads

### Docker startup issues

- verify ports `3000` and `8000` are free
- check container logs with `docker-compose logs`

## License

See `LICENSE` for details.
