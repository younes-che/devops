
#!/bin/sh
set -eu

BACKUP_DIR="/backups"

while true; do
    TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")

    echo "Starting database backups..."

    PGPASSWORD="$AUTHENTIK_DB_PASSWORD" pg_dump \
        -h postgresql \
        -U "$AUTHENTIK_DB_USER" \
        -d "$AUTHENTIK_DB_NAME" \
        -Fc \
        -f "$BACKUP_DIR/authentik_$TIMESTAMP.dump"

    PGPASSWORD="$DASHBOARD_DB_PASSWORD" pg_dump \
        -h postgresql \
        -U "$DASHBOARD_DB_USER" \
        -d "$DASHBOARD_DB_NAME" \
        -Fc \
        -f "$BACKUP_DIR/dashboard_$TIMESTAMP.dump"

    echo "Both database backups completed."

    find "$BACKUP_DIR" -type f -mtime +7 -delete

    echo "Old backups cleaned up."
    echo "Next backup in 24 hours."

    sleep 86400
done
