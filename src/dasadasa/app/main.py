"""FastAPI application composition root."""
from fastapi import FastAPI

from dasadasa.app.web.static import mount_static_files
from dasadasa.core.config.settings import get_settings

settings = get_settings()
app = FastAPI(title=settings.app_name, debug=settings.app_debug)

mount_static_files(app)

# Synthetic UI preview routes are deliberately excluded from production.
if settings.app_env.lower() in {"local", "test"}:
    from dasadasa.app.web.preview.router import router as preview_router

    app.include_router(preview_router)


@app.get("/health/live", tags=["health"])
async def liveness() -> dict[str, str]:
    """Indicate that the process is alive; dependency readiness is a separate concern."""
    return {"status": "ok"}
