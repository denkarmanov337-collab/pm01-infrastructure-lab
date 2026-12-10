# Отчет S1-03 (Вариант 2.1)

## 1. docker compose ps
Контейнеры nginx, app, db запущены и работают.

## 2. GET /api/health
HTTP/1.1 200 OK
{"status":"ok","database":"connected","service":"pm01-tickets"}

## 3. POST /api/tickets (unit_code=LT-21)
HTTP/1.1 201 Created
{"ticket":{"id":"1","company":"TechStore","variant":"1.1","unit_code":"LT-21","title":"Заявка для Склада №1 (LogiTrans)","category":"Оборудование","priority":"normal","status":"open",...}}

## 4. GET /api/tickets
{"count":1,"tickets":[{"id":"1","company":"TechStore","variant":"1.1","unit_code":"LT-21",...}]}

## 5. SQL SELECT
id | company | variant | unit_code | title | status
1  | TechStore | 1.1 | LT-21 | Заявка для Склада №1 (LogiTrans) | open
