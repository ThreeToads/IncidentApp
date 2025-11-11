# Система управления инцидентами

### Реализована на DRF + Postgres

## Инструкция по установке и запуску:

```
0. Создайте виртуальное окружение python -m venv venv
1. git clone https://github.com/ThreeToads/IncidentApp
2. Создайте файл .env  по примеру example.env
3. Запустите docker-compose.yml: docker compose up --build
4. Создайте суперпользователя docker compose exec auth_app_backend python manage.py createsuperuser
```

### Проверка работоспособности:

```
По маршрутам:
http://127.0.0.1:8000/swagger/
http://127.0.0.1:8000/admin/
```

### Примеры эндпоинтов по пути 127.0.0.1:8000/ :

| Метод  | URL                           | Описание                                    |
|--------|-------------------------------|--------------------------------------------|
| `POST` | `/api/incidents/create/`      | Создать новый инцидент                      |
| `GET`  | `/api/incidents/`             | Получить список всех инцидентов (фильтр по `status`) |
| `PATCH`| `/api/incidents/<id>/update/` | Обновить статус инцидента                   |
| `GET`  | `/swagger/`                   | Swagger UI документация                     |
