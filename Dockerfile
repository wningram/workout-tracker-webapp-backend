FROM python:3.14-alpine

WORKDIR /app

COPY dist/ dist/

# Dependencies install automatically from package metadata
RUN pip install --no-cache dist/workout_tracker_webapp_backend*.whl

EXPOSE 8000

ENTRYPOINT [ "workout-tracker-webapp-backend" ]