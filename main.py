from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from api.routes import student_routes, course_routes, grade_routes
import services.config_service as config_service

app = FastAPI(
    title="Academic Management System",
    description="A RESTful API for managing students, courses, and grades.",
    version="1.0.0"
)

@app.on_event("startup")
async def startup():
    try:
        await config_service.setup()
    except Exception as e:
        app.logger.error(f"Failed to initialize configuration: {e}")
        raise

@app.on_event("shutdown")
async def shutdown():
    try:
        await config_service.teardown()
    except Exception as e:
        app.logger.error(f"Failed to clean up resources: {e}")
        raise

app.include_router(
    student_routes.router,
    prefix="/students",
    tags=["Students"],
    responses={404: {"description": "Student not found"}}
)

app.include_router(
    course_routes.router,
    prefix="/courses",
    tags=["Courses"],
    responses={404: {"description": "Course not found"}}
)

app.include_router(
    grade_routes.router,
    prefix="/grades",
    tags=["Grades"],
    responses={404: {"description": "Grade not found"}}
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    app.logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)