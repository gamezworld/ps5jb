import hashlib
import json
import os
import socket
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

PORT = 8090
PAYLOAD_DIR = "payloads"


def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


class PayloadHostHandler(SimpleHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/payloads.json":
            host_ip = self.headers.get("Host") or f"{get_local_ip()}:{PORT}"
            payloads = []
            os.makedirs(PAYLOAD_DIR, exist_ok=True)

            for fname in sorted(os.listdir(PAYLOAD_DIR)):
                if fname.lower().endswith((".elf", ".bin")):
                    fpath = os.path.join(PAYLOAD_DIR, fname)
                    with open(fpath, "rb") as f:
                        sha256 = hashlib.sha256(f.read()).hexdigest()

                    clean_id = (
                        os.path.splitext(fname)[0].lower().replace(" ", "-")
                    )
                    payloads.append({
                        "id": clean_id,
                        "name": os.path.splitext(fname)[0],
                        "filename": fname,
                        "url": f"http://{host_ip}/{PAYLOAD_DIR}/{fname}",
                        "sha256": sha256,
                        "description": "Hosted on local PC",
                        "version": "1.0",
                        "category": "Local Host",
                    })

            body = json.dumps(
                {"name": "My Local PC Host", "payloads": payloads}, indent=2
            ).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().do_GET()


if __name__ == "__main__":
    os.makedirs(PAYLOAD_DIR, exist_ok=True)
    ip = get_local_ip()
    print(f"Server running! Add this URL to pldmgr on your PS5:")
    print(f"  http://{ip}:{PORT}/payloads.json")
    print(f"\nOpen the payload selector:")
    print(f"  http://{ip}:{PORT}/")
    ThreadingHTTPServer(("0.0.0.0", PORT), PayloadHostHandler).serve_forever()
