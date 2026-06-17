from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from app.setting import get_setting
from app.routers import books, orders
from app.auth import router
from app.database import create_table
from fastapi.staticfiles import StaticFiles
import time

setting = get_setting()

app = FastAPI(
    title= setting.app_name,
    description= "We deal with all kind of books. You can order from everywhere",
    version= setting.app_version
)

create_table()

app.include_router(books.router)
app.include_router(orders.router)
app.include_router(router.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = True,
    allow_headers = ["*"],
    allow_methods = ["*"]
)

@app.middleware("http")
async def track_time(request : Request, call_next):

    start_time = time.time()

    response = await call_next(request)

    time_track = time.time() - start_time

    response.headers["X_TRACK_TIME"] = f"{time_track}"

    return response

app.mount(
    "/uploaded_files",
    StaticFiles(directory = "uploaded_files"),
    name="uploaded_files"
)

@app.get("/", status_code=status.HTTP_200_OK)
def hero():

    return {
        "message" : "Welcome to the book store"
    }