"""FastAPI application composition root."""
from fastapi import FastAPI

from dasadasa.app.web.static import mount_static_files
from dasadasa.core.config.settings import get_settings

settings = get_settings()
app = FastAPI(title=settings.app_name, debug=settings.app_debug)

mount_static_files(app)


@app.get("/health/live", tags=["health"])
async def liveness() -> dict[str, str]:
    """Indicate that the process is alive; dependency readiness is a separate concern."""
    return {"status": "ok"}
