"""Run a small local server so another device on the same Wi-Fi can open the test app."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import os, socket

PORT = 8080
ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

def lan_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        sock.close()

print("\nMelobook PWA Iteration-01 測試伺服器已啟動")
print(f"本機開啟： http://127.0.0.1:{PORT}/")
print(f"同一個 Wi‑Fi 的手機開啟： http://{lan_ip()}:{PORT}/")
print("按 Ctrl + C 停止。\n")
ThreadingHTTPServer(("0.0.0.0", PORT), SimpleHTTPRequestHandler).serve_forever()
