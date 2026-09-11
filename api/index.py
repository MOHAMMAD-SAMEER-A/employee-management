import os
import sys
import traceback
from pathlib import Path

# Add project root to sys.path
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

# Ensure instance/temp paths point to /tmp on Vercel
if os.environ.get("VERCEL"):
    os.environ.setdefault("FLASK_ENV", "production")

try:
    from app import create_app
    env_name = os.getenv("FLASK_ENV", "production")
    app = create_app(env_name)
    handler = app
except Exception as e:
    error_trace = traceback.format_exc()
    print("CRITICAL STARTUP ERROR:\n", error_trace, file=sys.stderr)

    # Fallback WSGI app to display the exact startup crash details
    def handler(environ, start_response):
        status = "500 Internal Server Error"
        response_headers = [("Content-type", "text/plain; charset=utf-8")]
        start_response(status, response_headers)
        output = f"Vercel Serverless Function Startup Crash:\n\n{error_trace}"
        return [output.encode("utf-8")]

    app = handler

if __name__ == "__main__":
    if hasattr(app, "run"):
        app.run()

