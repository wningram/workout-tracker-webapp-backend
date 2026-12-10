from typing import Annotated
from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class DifficultyLevels(StrEnum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class TrainingFocuses(StrEnum):
    STRENGTH = "strength"
    CARDIO = "cardio"
    FLEXIBILITY = "flexibility"
    MIXED = "mixed"


class PlanCreationRequest(BaseModel):
    model_config = ConfigDict(frozen=True)

    plan_name: Annotated[str, Field(alias="planName")]
    description: str
    duration_weeks: Annotated[int, Field(alias="durationWeeks")]
    start_date: Annotated[datetime, Field(alias="startDate")]
    difficulty_level: Annotated[
        DifficultyLevels,
        Field(
            alias="difficultyLevel",
        ),
    ]
    training_focus: Annotated[TrainingFocuses, Field(alias="trainingFocus")]
    hours_per_week: Annotated[int, Field(alias="hoursPerWeek")]
