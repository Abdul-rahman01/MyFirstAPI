import time
from fastapi import Request

"""A middleware acts as a bridge btw different applications, databases, and operating systems, enabling them to communicate, share data, and interoperate seamlessly"""
"""In FastAPI, a middleware is a function or class that intercepts and processes every incoming request before it reaches the intended endpoint, and every outgoing response before it is sent back to thr client"""
async def timing_middleware(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start:.4f}s"
    return response