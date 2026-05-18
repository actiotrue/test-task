# Описание

Веб-приложение для загрузки, хранения и отображения информации о случайных людях с API [randomdatatools.ru](https://randomdatatools.ru/developers/).

## Стек технологий

### Backend: FastAPI
- Современный стандарт для создания API. Так как сервис небольшой, то этот фреймворк хорошо подходит для нашей задачи. 

### База данных: PostgreSQL
- Так как данных может быть много и нам понадобиться пагниация, то выбрали PostgreSQL.

### Frontend: Vue 3 + TypeScript + Vite
- Vue обеспечивает удобное управление состоянием таблицы с пагинацией.

### Архитектурные паттерны
- **Repository Pattern** — отделяет логику доступа к данным от бизнес-логики.
- **Service Layer** — инкапсулирует взаимодействие с внешним API и БД.
- **Dependency Injection** — FastAPI-роутеры получают сервисы через зависимости.

## Переменные окружения

Скопируйте примеры и адаптируйте под своё окружение.

```env
DB_NAME="your-db-name"
DB_HOST="localhost"
DB_PORT="5432"
DB_PASSWORD="postgres"
DB_USER="postgres"
CORS_ORIGINS="http://localhost,http://localhost:5173"
VITE_API_URL="http://localhost:8000/api/v1"
```

## Локальный запуск

### 1. Запуск PostgreSQL

Убедитесь, что PostgreSQL запущен и доступен по адресу из `DB_HOST`. Либо запустите контейнер:

```bash
docker run -d \
  --name postgres \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=test_task_yadro \
  -p 5432:5432 \
  postgres:17-alpine
```

### 2. Backend

```bash
cd backend
cp .env.example .env
uv sync
scritps/migrate.sh
uv run fastapi dev
```

При старте сервер автоматически загрузит 1000 случайных людей из API.

### 3. Frontend

```bash
cd frontend
cp .env.example .env
bun install
bun run dev
```

Приложение будет доступно по адресу http://localhost:5173.

## Запуск в Docker

```bash
docker compose up --build
```

После сборки:
- **Frontend** — http://localhost:5173
- **Backend API** — http://localhost:8000
- **Swagger Docs** — http://localhost:8000/docs

При первом запуске backend автоматически:
1. Применяет миграции Alembic
2. Загружает 1000 случайных людей из randomdatatools.ru

## Запуск тестов

```bash
cd backend
uv sync --group dev
uv run pytest
```

Тесты покрывают сервисный слой (загрузка с внешнего API, работа с БД) и e2e-тесты API-роутов. Внешний API замокан через `respx`.
