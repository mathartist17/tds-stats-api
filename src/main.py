from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
import uuid
import time
from statistics import mean

app = FastAPI()

MY_EMAIL = "25f1002053@ds.study.iitm.ac.in"

ALLOWED_ORIGIN = "https://dash-18auot.example.com"

app.add_middleware(
    CORSMiddleware,
    allow_origins = [ALLOWED_ORIGIN],
    allow_credentials = True,
    allow_methods = ["GET", "OPTIONS"],
    allow_headers = ["*"]
)

# Custom middleware to add X-Request-ID and X-Process-Time headers
@app.middleware("http")
async def add_request_id_and_timing(request: Request, call_next):
    request_id = str(uuid.uuid4())
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time

    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = str(process_time)

    return response

# @app.options("/stats")
# async def options_stats(request: Request):
#     origin = request.headers.get("origin")
#     print(f"DEBUG: Received origin: '{origin}'")
#     print(f"DEBUG: Allowed origin: '{ALLOWED_ORIGIN}'")
#     print(f"DEBUG: Match? {origin.lower() == ALLOWED_ORIGIN.lower()}")

#     if origin == ALLOWED_ORIGIN:
#         return Response(
#             status_code = 200,
#             headers = {
#                 "Access-Control-Allow-Origin": ALLOWED_ORIGIN,
#                 "Access-Control-Allow-Credentials": "true",
#                 "Access-Control-Allow-Methods": "GET, OPTIONS",
#                 "Access-Control-Allow-Headers": "*"
#             }
#         )
#     else:
#         return Response(status_code=200)

@app.get("/stats")
async def get_stats(values: str = None):
    """
    Example: GET /stats?value=1,2,3,4,5
    Returns: {"email": "...", "count": 5, "sum": 15, "min": 1, "max": 5, "mean": 3.0}
    """

    if not values:
        return JSONResponse(
            status_code = 400,
            content = {"error": "Missing 'values' query parameter"}
        )

    try:
        numbers = [int(x.strip()) for x in values.split(",")]

        count = len(numbers)
        total = sum(numbers)
        minimum = min(numbers)
        maximum = max(numbers)
        average = mean(numbers)

        return {
            "email": MY_EMAIL,
            "count": count,
            "sum": total,
            "min": minimum,
            "max": maximum,
            "mean": average
        }
    except Exception as error:
        return JSONResponse(
            status_code = 400,
            content={"error": f"Invalid input: {str(error)}"}
        )
