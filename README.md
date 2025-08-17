# Название проекта

Коротко: REST API для работы с данными (создание, чтение, обновление, удаление), класс для работы с БД и документация.

## О задаче

Цель — реализовать REST API и класс(ы) для работы с базой данных. Обязательно: добавить документацию в README.md. Дополнительно: Swagger-документация, публикация на хостинге и покрытие кода тестами.

## Что реализовано

*   Класс для работы с БД: инкапсулирует соединение, CRUD-операции, транзакции, обработку ошибок.
*   REST API: CRUD над сущностью Submission, пагинация, сортировка, валидация входных данных и единый формат ошибок.
*   Конфигурация через переменные окружения: `FSTR_DB_HOST`, `FSTR_DB_PORT`, `FSTR_LOGIN`, `FSTR_PASS` (+ `FSTR_DB_NAME`).
*   Swagger / OpenAPI (см. раздел Swagger).
*   Тесты (DB-класс и REST API) — см. раздел Тесты.
*   Примеры вызовов для локального запуска и (если развернуто) для прод-хостинга.

## Архитектура

```mermaid
flowchart TD
    A[Client] --> B[HTTP Router]
    B --> C[Controller/Handler]
    C --> D[Service: business logic]
    D --> E[Repository/DB class]
    E --> F[(Database)]
    D --> G[Validation/DTO]
    C --> H[Error handler -> 4xx/5xx]
    style F fill:#e3f2fd,stroke:#64b5f6
    style E fill:#e8f5e9,stroke:#66bb6a
    style D fill:#fff8e1,stroke:#ffca28