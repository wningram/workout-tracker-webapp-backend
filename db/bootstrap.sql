-- Run with psql as a PostgreSQL administrator, connected to an existing database.
-- This creates new objects and stops if the role or database already exists.
\set ON_ERROR_STOP on

CREATE ROLE app_role WITH LOGIN;
\password app_role

CREATE DATABASE "workout-tracker-app-db" OWNER app_role;
