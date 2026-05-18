#!/bin/bash

set -e

if [ -z "$1" ]; then
  echo "Ошибка: Укажите название миграции."
  echo "Использование: $0 \"Название миграции\""
  exit 1
fi

MIGRATION_NAME="$1"

uv run alembic revision --autogenerate -m "$MIGRATION_NAME"