import os
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# Import all models so alembic can see them
from workout_tracker_webapp_backend.db.models import (  # noqa: F401
    # TODO Add new tables here
    Base,
    Workouts,
    Locations,
    WorkoutSessions,
    WorkoutEntries,
)

import dotenv
import boto3
import json

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
target_metadata = Base.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.

dotenv.load_dotenv("../.env")


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


try:

    def get_aurora_url() -> str:
        if os.environ.get("APP_ENV", "dev").lower() == "dev":
            return os.environ.get(
                "DEV_DATABASE_URL",
                "postgresql+psycopg://app_role:password@localhost/workout-tracker-app-db",
            )

        if not (secret_arn := os.environ.get("DB_SECRET_ARN")):
            raise EnvironmentError("'DB_SECRET_ARN' env var must be set in prod")
        secrets_client = boto3.client("secretsmanager")
        secret = json.loads(
            secrets_client.get_secret_value(SecretId=secret_arn)["SecretString"]
        )

        return (
            f"postgresql+psycopg://{secret['username']}:{secret['password']}"
            f"{secret['host']}:{secret.get('port', 5432)}/{secret['dbname']}"
        )

    config.set_main_option("sqlalchemy.url", get_aurora_url())
except Exception as exc:
    if "n" in (result := input("Auto db url config failed. Continue? (Y/n):")).lower():
        raise exc

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
