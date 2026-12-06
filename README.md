# workout-tracker-webapp
Web app for planning and tracking gym workouts.

## Database setup

Run `psql -U postgres -d postgres -f db/bootstrap.sql` with a PostgreSQL
administrator account. The script prompts for the new `app_role` password and
creates `workout-tracker-app-db` with that role as its owner. It expects both
the role and database not to exist already.

Set `DEV_DATABASE_URL` to a SQLAlchemy URL using the chosen password, for example
`postgresql+psycopg://app_role:<password>@localhost/workout-tracker-app-db`.
URL-encode any special characters in the password.
