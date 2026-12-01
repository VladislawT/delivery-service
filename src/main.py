import uvicorn


def run_application() -> None:
    """
    Запускает приложение FastAPI с помощью сервера Uvicorn.
    """
    uvicorn.run(
        "delivery_service.main.app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )


if __name__ == "__main__":
    run_application()
