#!/bin/sh
set -e

# Starts as root only to hand the data volume to the app user (volumes created
# by earlier images are owned by root), then drops privileges for good.
chown -R app:app /app/data

exec setpriv --reuid=app --regid=app --clear-groups "$@"
