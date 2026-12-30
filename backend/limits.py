"""Request size and rate limits.

The counters live in memory, so they apply per server process. Behind a
reverse proxy, run uvicorn with --proxy-headers so clients are told apart.
"""

import time

from starlette.responses import JSONResponse


class RequestLimitMiddleware:

    def __init__(self, app, max_body_bytes, requests_per_minute):
        self.app = app
        self.max_body_bytes = max_body_bytes
        self.requests_per_minute = requests_per_minute
        self.window_start = time.monotonic()
        self.counts = {}

    def _rate_limited(self, client):
        now = time.monotonic()
        if now - self.window_start >= 60:
            self.window_start = now
            self.counts = {}
        self.counts[client] = self.counts.get(client, 0) + 1
        return self.counts[client] > self.requests_per_minute

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        client = (scope.get("client") or ("unknown",))[0]
        if scope["path"] != "/health" and self._rate_limited(client):
            response = JSONResponse(
                {"detail": "Too many requests. Try again in a minute."},
                status_code=429,
                headers={"Retry-After": "60"},
            )
            return await response(scope, receive, send)

        # Read the body here so that chunked uploads are also limited
        body = b""
        more = True
        while more:
            message = await receive()
            if message["type"] == "http.disconnect":
                return
            body += message.get("body", b"")
            more = message.get("more_body", False)
            if len(body) > self.max_body_bytes:
                response = JSONResponse(
                    {"detail": "Request is too large."}, status_code=413
                )
                return await response(scope, receive, send)

        delivered = False

        async def replay():
            nonlocal delivered
            if delivered:
                return await receive()
            delivered = True
            return {"type": "http.request", "body": body, "more_body": False}

        await self.app(scope, replay, send)
