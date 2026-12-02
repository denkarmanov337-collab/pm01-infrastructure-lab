# Спринт 1 · Развёртывание инфраструктуры

Первый спринт учит **работать с Linux и Git, запускать веб-сервер, понимать HTTP и проверять REST API и PostgreSQL**. Задания выполняются в порядке S1-01 → S1-02 → S1-03. Инцидент выдаётся отдельно, после изучения необходимых инструментов.

## Задания

- [S1-01 · Linux, Git, Codespaces, основы SSH/SFTP](tasks/S1-01.md). **Docker пока не нужен.**
- [S1-02 · Веб-сервер Nginx и HTTP](tasks/S1-02.md). Запуск готового Compose; собственная страница, HTTP 200 и журнал.
- [S1-03 · Docker Compose, PostgreSQL и REST API](tasks/S1-03.md). Проверка сервисов, GET/POST/PATCH, SQL и выбранный API-клиент.

Индивидуальные условия и критерии сдачи в **YouGile** имеют приоритет над демонстрационными примерами. Не путайте резервный вариант `1.5` с назначенными вариантами.

## Подробные инструкции

| Тема | Файл |
|---|---|
| Как компоненты соединены | [Карта архитектуры](guides/КАРТА_АРХИТЕКТУРЫ.md) |
| Первое знакомство с контейнерами | [Docker и Compose пошагово](guides/DOCKER_COMPOSE_С_НУЛЯ.md) |
| Docker на Windows | [Установка и работа на Windows](guides/DOCKER_WINDOWS.md) |
| Docker на Linux | [Установка и работа на Linux](guides/DOCKER_LINUX.md) |
| Docker на macOS | [Установка и работа на macOS](guides/DOCKER_MACOS.md) |
| Nginx, сайты и журналы | [Nginx и HTTP на практике](guides/NGINX_HTTP_ПРАКТИКА.md) |
| FTP, FTPS, SSH, SFTP и FileZilla | [От подключения до передачи файла](guides/SSH_SFTP_FILEZILLA.md) |
| `curl`, Bruno, Postman, Insomnia | [Подробная лаборатория API](guides/АПИ_КЛИЕНТЫ_И_CURL.md) |
| SQL, PostgreSQL, psql | [Пошаговая работа с базой](guides/POSTGRESQL_ПРАКТИКА.md) |

## Что можно открыть и выполнить

- [Набор HTTP-запросов](requests/PM01_Sprint1.http) для VS Code REST Client;
- [Примеры curl](requests/PM01_Sprint1_curl_examples.sh) — показывают GET, не меняя данные;
- [JSON для POST](requests/create-ticket.json) — сперва заменить `unit_code` своим;
- [JSON для PATCH](requests/update-status.json) — изменение статуса заявки;
- [Шаблон дневника](../common/templates/ШАБЛОН_ДНЕВНИКА.md), [отчёт спринта](templates/ШАБЛОН_ОТЧЕТА_СПРИНТ1.md).

## Служебные команды лаборатории

Они находятся в корневой папке `scripts/` и используются при работе со стендом в разных спринтах.

```bash
python3 scripts/select_variant.py 3.5  # укажите свой вариант
python3 scripts/verify_structure.py
bash scripts/preflight.sh
# Ниже — только после изучения Docker и запуска стенда:
bash scripts/import_seed.sh
python3 scripts/check_lab.py
```

Нужно запускать команды **из корня репозитория**. В Linux Codespaces они одинаковы для студентов с Windows, Linux и macOS.

## Что не входит в эту папку

Сценарии создания неисправностей и ответы на инциденты сюда не публикуются до выдачи. Преподаватель предоставляет их отдельно, когда подходит срок работы.
