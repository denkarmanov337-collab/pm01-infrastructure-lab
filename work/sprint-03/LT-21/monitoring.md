# S3-01 · Мониторинг и диагностика инфраструктуры

- Компания / подразделение: LogiTrans / Склад №1
- Вариант: 2.1
- ID: LT-21

## 1. Факты о состоянии стенда

- `docker compose ps`:
  - `pm01-lab-db-1` — Healthy
  - `pm01-lab-app-1` — Up
  - `pm01-lab-nginx-1` — Up (127.0.0.1:8080->80/tcp)
- `GET /api/health` → HTTP 200, `{"status":"ok","database":"connected","service":"pm01-tickets"}`
- `GET /api/info` → HTTP 200 (LogiTrans / вариант 2.1 / LT-21)

## 2. HTTP-запросы и журнал Nginx

Выполнены запросы:
- `GET http://127.0.0.1:8080/api/health` → HTTP 200
- `GET http://127.0.0.1:8080/api/s3-check-LT-21` → HTTP 404
  - тело ответа: `{"error":"Маршрут не найден","path":"/api/s3-check-LT-21"}`

Строки журнала Nginx (запрос и статус совпадают):
- `"GET /api/health HTTP/1.1" 200`
- `"GET /api/s3-check-LT-21 HTTP/1.1" 404`
- `"GET /api/tickets HTTP/1.1" 200`

## 3. Назначение SELECT 1 в /api/health

`/api/health` выполняет минимальный запрос `SELECT 1` к PostgreSQL. Он не читает данные, но подтверждает, что соединение с БД установлено и сервер отвечает. Если `SELECT 1` не выполняется, health не возвращает 200 (или возвращает `database: disconnected`/ошибку), что сигнализирует о недоступности БД.

## 4. Опыт health/tickets при трёх состояниях БД

| Состояние БД | Подтверждение состояния db | /api/health | /api/tickets | Объяснение |
|---|---|---|---|---|
| Доступна | `pm01-lab-db-1` Healthy | 200, `database: connected` | 200 | Штатная работа, `SELECT 1` проходит |
| Недоступна (`docker compose stop db`) | `db` Exited | 502 Bad Gateway | 502 Bad Gateway | Приложение потеряло соединение с БД и перестало отвечать; nginx вернул 502 (`Connection refused` к app:3000) |
| Восстановлена (`docker compose start db`, затем `docker compose down && docker compose up -d`) | `db` Healthy | 200, `database: connected` | 200 | После восстановления БД и пересоздания сети/контейнеров сервис снова работает |

После опыта сервисы работают: `/api/health` → 200, `/api/tickets` → 200.

## 5. Анализ PCAP (Wireshark)

- Фильтр: `http.request.uri contains "s3-check" || http.request.uri contains "health"`
- В PCAP виден HTTP-трафик к стенду: запросы `GET /api/health`, `GET /api/s3-check-LT-21`, ответы 200 и 404 соответственно.
- IP/порты: клиент → `127.0.0.1:8080` (nginx), далее upstream `app:3000`.
- Вывод: трафик подтверждает запросы и статусы, совпадающие с журналом Nginx.

## 6. Вывод

Стенд LT-21 работает штатно; `/api/health` и `/api/tickets` возвращают 200 при доступной БД. Индивидуальный неверный маршрут `/api/s3-check-LT-21` возвращает 404 и фиксируется в журнале Nginx. При недоступной БД приложение теряет соединение, nginx отдаёт 502; после восстановления БД и пересоздания контейнеров сервис возвращается в рабочее состояние.