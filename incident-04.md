# INC-04. Потеря заявок

Компания, участники, вариант и ветка общего стенда — LogiTrans, вариант 2.1 / LT-21, ветка sprint-04/incident-04

## 1. Исходная заявка и симптомы

- Время создания копии UTC: 2026-12-24 11:24:13 UTC
- Исходная запись из labdb: id=5, unit_code=LT-21, title=Backup test LT-21, status=open
- /api/info на 18081: {"company":"LogiTrans","variant":"2.1","unit_code":"LT-21","unit_name":"Склад №1"}
- health/tickets на 18081 до восстановления: connected / {"count":0,"tickets":[]}
- SQL в inc04 по ID до восстановления: 0 строк
- labdb до восстановления: 5 строк, inc04: 0 строк
- Гипотеза: второй API подключён к пустой БД inc04; рабочая labdb не пострадала

## 2. Проверка A и B, выбор копии

- Исходный список REF сохранён до имитации сбоя: /home/codespace/pm04-ref.HVe5K4
- REF:
  - a6120ec9dea74f04ff25be44dbdc2c424f2ed2fa0a47fb9e07bd53096edb43c  A.dump
  - a6120ec9dea74f04ff25be44dbdc2c424f2ed2fa0a47fb9e07bd53096edb43c  B.dump
- Результат: A.dump: OK, B.dump: FAILED
- Выбран GOOD=A.dump
- Оглавление: TABLE DATA public tickets

## 3. Целевая БД и восстановление

- База: inc04
- Команда: pg_restore -U labuser -d inc04 --data-only --schema=public --single-transaction --exit-on-error < "$D/$GOOD"
- Код выхода: 0
- Параметры: --data-only и --schema=public загружают только данные в уже созданную схему, --single-transaction и --exit-on-error отменяют загрузку при ошибке

## 4. SQL и API до и после

| Проверка | До | После |
|---|---|---|
| health на 18081 | connected | connected |
| tickets на 18081, id, код, заголовок, статус | [] | id=5, LT-21, Backup test LT-21, open |
| SQL в inc04 по ID | 0 строк | 1 строка |
| Число строк labdb и inc04 | 5 / 0 | 5 / 5 |

## 5. Время, потери и вклад участников

- Начало диагностики UTC: 2026-12-24 11:35:11 UTC
- Успешная проверка UTC: 2026-12-24 11:38:30 UTC
- Длительность: 3 мин 19 с
- Контрольных записей было 1, вернулось 1, потеряно 0. Остальные записи по полям не сверяли.

| Личный код | Роль | Моя проверка и место доказательства |
|---|---|---|
| LT-21 | Подготовка стенда | Запуск варианта 2.1, контрольная заявка id=5 в API и SQL, свежий дамп labdb (11:24:13 UTC), раздел 1 |
