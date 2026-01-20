#!/usr/bin/env python3
"""
Simple HTTP server for serving the AI Academic Copilot frontend
Run this to serve the frontend on http://localhost:3000
"""
import http.server
import socketserver
import os
from pathlib import Path

PORT = 3000
FRONTEND_DIR = Path(__file__).parent / "frontend"

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)
    
    def log_message(self, format, *args):
        """Override to customize logging"""
        print(f"[{self.log_date_time_string()}] {format % args}")

def run_server():
    """Run the HTTP server"""
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"""
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║   🎓 AI ACADEMIC COPILOT FRONTEND SERVER                      ║
║                                                                ║
║   Frontend running at: http://localhost:{PORT}                  ║
║   Backend API at:      http://127.0.0.1:8000                  ║
║                                                                ║
║   Press CTRL+C to stop the server                             ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
""")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n[Server] Shutting down gracefully...")
            httpd.shutdown()
            print("[Server] Frontend server stopped.")

if __name__ == "__main__":
    if not FRONTEND_DIR.exists():
        print(f"❌ Error: Frontend directory not found at {FRONTEND_DIR}")
        exit(1)
    
    if not (FRONTEND_DIR / "index.html").exists():
        print(f"❌ Error: index.html not found in {FRONTEND_DIR}")
        exit(1)
    
    run_server()
