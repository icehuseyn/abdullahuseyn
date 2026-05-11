import json
from datetime import datetime

from starlette.middleware.base import BaseHTTPMiddleware


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):

        response = await call_next(request)

        log_data = {
            "ip": request.client.host,
            "path": request.url.path,
            "method": request.method,
            "status_code": response.status_code,
            "timestamp": datetime.utcnow().isoformat()
        }

        try:
            with open("app/logs/logs.json", "a") as log_file:
                log_file.write(json.dumps(log_data) + "\n")
        except Exception as e:
            print("Logging error:", e)

        return response