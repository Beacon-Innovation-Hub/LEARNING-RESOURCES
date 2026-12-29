#!/bin/bash
set -euo pipefail
# Dedicated local Compose project only. Never restore into the source database.
umask 077
mkdir -p backups
archive=$(mktemp backups/deploylab-XXXXXX.dump)
target="deploylab_restore_$(date +%s)_${RANDOM}"
started=$SECONDS
docker compose exec -T db pg_dump -U deploylab_owner -d deploylab -Fc > "$archive"
test -s "$archive"
sha256sum "$archive"
docker compose exec -T db pg_restore --list < "$archive" > "${archive}.contents"
# createdb fails if the target already exists; no destructive overwrite.
docker compose exec -T db createdb -U deploylab_owner "$target"
docker compose exec -T db pg_restore -U deploylab_owner -d "$target" --exit-on-error --no-owner --no-privileges < "$archive"
query="SELECT sku || ':' || name || ':' || stock FROM inventory_item ORDER BY sku"
docker compose exec -T db psql -U deploylab_owner -d deploylab -v ON_ERROR_STOP=1 -Atc "$query" > "${archive}.source"
docker compose exec -T db psql -U deploylab_owner -d "$target" -v ON_ERROR_STOP=1 -Atc "$query" > "${archive}.restored"
test -s "${archive}.source"
cmp "${archive}.source" "${archive}.restored"
echo "Restored synthetic inventory verified in $target; original database untouched."
echo "Archive: $archive; local drill elapsed: $((SECONDS - started)) seconds."
echo "The restore database is retained for inspection; no automatic deletion."
