from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .api import models as models_router
from .api import profiles as profiles_router
from .database import Base, engine, get_session
from .models import Profile

app = FastAPI(title="MyLovChat Backend")


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.middleware("http")
async def inject_profile(request: Request, call_next):
    request.state.profile = None
    profile_header = request.headers.get("x-profile-id")

    if profile_header:
        try:
            profile_id = int(profile_header)
        except ValueError:
            return JSONResponse(status_code=400, content={"detail": "Invalid profile identifier"})

        with get_session() as session:
            profile = session.get(Profile, profile_id)
            if not profile:
                return JSONResponse(status_code=404, content={"detail": "Profile not found"})
            request.state.profile = profile.to_dict()

    response = await call_next(request)
    return response


app.include_router(models_router.router)
app.include_router(profiles_router.router)
