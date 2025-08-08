import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles

app = FastAPI()
editor_content = [""]  # Tek metin, bir array içinde tutuluyor
connected = set()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connected.add(websocket)
    try:
        # Bağlanınca mevcut içeriği gönder
        await websocket.send_text(editor_content[0])
        while True:
            data = await websocket.receive_text()
            editor_content[0] = data
            # Sadece diğer kullanıcılara gönder, kendine tekrar gönderme!
            for conn in connected:
                if conn != websocket:
                    await conn.send_text(data)
    except WebSocketDisconnect:
        connected.remove(websocket)

app.mount("/", StaticFiles(directory="frontend", html=True), name="static")