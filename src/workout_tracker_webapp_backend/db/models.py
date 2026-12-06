from datetime import timedelta, datetime

from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped, relationship
from sqlalchemy import Identity, CheckConstraint, String


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(Identity(always=True), primary_key=True)


class Workouts(Base):
    __tablename__ = "workouts"

    reps: Mapped[int] = mapped_column()
    sets: Mapped[int] = mapped_column()
    rest_time: Mapped[timedelta] = mapped_column()
    estimated_duration: Mapped[timedelta] = mapped_column()


class Locations(Base):
    __tablename__ = "locations"

    name: Mapped[str] = mapped_column(String(30))
    coordinates: Mapped[str] = mapped_column(String(45))


class WorkoutSessions(Base):
    __tablename__ = "workout_sessions"

    session_date: Mapped[datetime] = mapped_column()
    location: Mapped[Locations] = relationship()
    fatigue_level: Mapped[int] = mapped_column(
        CheckConstraint(
            "fatigue_level >= 0 && fatigue_level <= 5",
            "ck_fatigue_range",
        )
    )


class WorkoutEntries(Base):
    __tablename__ = "workout_entries"

    workout: Mapped[Workouts] = relationship()
    actual_reps: Mapped[int] = mapped_column()
    actual_sets: Mapped[int] = mapped_column()
    average_actual_rest_time: Mapped[timedelta] = mapped_column()
    actual_duration: Mapped[timedelta] = mapped_column()
    workout_session: Mapped[WorkoutSessions] = relationship()
