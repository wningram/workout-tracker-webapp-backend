from workout_tracker_webapp_backend.api.models import PlanCreationRequest

from fastapi import APIRouter

plan_router = APIRouter(
    prefix="/plan",
    tags=["workout_plan"],
)


@plan_router.post("/create")
def create_plan_handler(data: PlanCreationRequest):
    # TODO Implement
    return 200
