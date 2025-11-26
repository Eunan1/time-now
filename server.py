#!/usr/bin/env python3
"""
Simple HTTP server to serve the time display web page.
"""

import http.server
import socketserver
import os
import sys
import webbrowser
from pathlib import Path

PORT = 8000

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers to allow API requests
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()

def main():
    # Change to the directory where this script is located
    os.chdir(Path(__file__).parent)
    
    Handler = MyHTTPRequestHandler
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"=" * 45)
        print(f"  Precise Time Display Server Running")
        print(f"=" * 45)
        print(f"\nServer URL: {url}")
        print(f"Serving from: {os.getcwd()}")
        print(f"\nOpening browser automatically...")
        print(f"\nPress Ctrl+C to stop the server\n")
        
        # Open the browser automatically
        try:
            webbrowser.open(url)
        except Exception as e:
            print(f"⚠ Could not open browser automatically: {e}")
            print(f"Please open {url} manually in your browser.")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n✓ Server stopped. Goodbye!")
            sys.exit(0)

if __name__ == "__main__":
    main()

