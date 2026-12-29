#!/bin/bash
set -euo pipefail
# Runs only when the disposable PostgreSQL volume is first initialized.
# psql quotes the password as an SQL literal; never echo the command or secret.
psql --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" --set=ON_ERROR_STOP=1 <<'SQL'
\getenv reader_password DEPLOYLAB_READER_PASSWORD
CREATE ROLE deploylab_reader LOGIN PASSWORD :'reader_password' NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT;
REVOKE CONNECT ON DATABASE deploylab FROM PUBLIC;
GRANT CONNECT ON DATABASE deploylab TO deploylab_reader;
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT USAGE ON SCHEMA public TO deploylab_reader;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO deploylab_reader;
SQL
