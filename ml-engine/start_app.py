"""
Launcher for EcoVision AI Satellite Environmental Monitoring Platform
Starts FastAPI server and automatically opens the browser.
"""

import sys
import os
import time
import webbrowser
import threading
from pathlib import Path

# Add ml-engine to sys.path
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

def open_browser_delayed(url: str, delay: float = 1.5):
    time.sleep(delay)
    print(f"\n🌐 Opening web application: {url}")
    webbrowser.open(url)

def main():
    port = int(os.environ.get("PORT", 8000))
    url = f"http://127.0.0.1:{port}"

    print("=" * 80)
    print("🌍 ECOVISION AI — SATELLITE ENVIRONMENTAL MONITORING PLATFORM")
    print("=" * 80)
    print(f"🚀 Server starting at: {url}")
    print("🛰️ Model: ViT-Base 111.7M Masked Autoencoder (MAE)")
    print("📡 Data Provider: Copernicus Sentinel-2 STAC API")
    print("=" * 80)

    # Launch browser thread
    threading.Thread(target=open_browser_delayed, args=(url,), daemon=True).start()

    # Start uvicorn server
    import server
    import uvicorn
    uvicorn.run(server.app, host="0.0.0.0", port=port, log_level="info")

if __name__ == "__main__":
    main()
