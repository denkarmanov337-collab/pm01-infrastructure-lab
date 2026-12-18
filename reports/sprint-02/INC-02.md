# INC-02 · Отчёт компании

## 1. Компания, участники, варианты и роли

- Компания / подразделение: LogiTrans / Склад №1
- Вариант: 2.1, код: LT-21
- Роль: Координатор и общий отчёт (аккаунты denkarmanov337-collab / danevic406)
- Распределение ролей:
  - Координатор и общий отчёт — подготовка ветки `sprint-02/incident-02`, восстановление стенда LT-21, запуск `--prepare`, фиксация факта нарушения, минимальное исправление, повторные проверки, составление общего отчёта.
  - S2-01 Linux/ACL — проверка `setfacl` (выдача/отзыв) и прав файла `status.txt`.
  - S2-02 PostgreSQL — схема `s2_lt`, таблица `shipments`, роли `s2_reader` и `s2_editor`, `roles.sql` и `db.md`.
  - S2-03 Сеть / Packet Tracer — VLAN 30/40, trunk, ACL.

## 2. Обращение: время, ожидаемая политика, фактическое поведение

- Время запуска подготовки инцидента: Fri Dec 18 09:22:05 UTC 2026.
- Время выполнения исправления (`REVOKE`): Fri Dec 18 09:27:50 UTC 2026.
- Ожидаемая политика S2-02:
  - `s2_reader` — только `SELECT` на `s2_lt.shipments`;
  - `s2_editor` — `SELECT`, `INSERT`, `UPDATE`; `DELETE` запрещён.
- Фактическое поведение после `bash incidents/INC-02/incident_02.sh --prepare`:
  - `\dp s2_lt.shipments` показал `s2_reader=ar/labuser` — роли читателя выдано табличное право `INSERT`;
  - попытка `INSERT` от имени `s2_reader` без `id` упала с `ERROR: permission denied for sequence shipments_id_seq`, что подтверждает наличие табличного права `INSERT` при отсутствии прав на последовательность.

## 3. Масштаб и исходные проверки (до изменения)

- До инцидента: `curl /api/health` → HTTP 200; `\dp s2_lt.shipments` → `s2_reader=r/labuser`, `s2_editor=arw/labuser`.
- После `--prepare` и до исправления:
  - `\dp s2_lt.shipments` → `s2_reader=ar/labuser`;
  - `SET ROLE s2_reader; INSERT ...` → отказ на sequence `shipments_id_seq` (табличное право INSERT присутствует);
  - `s2_editor`: `SELECT`, `INSERT`, `UPDATE` работают, `DELETE` → `permission denied for table shipments`;
  - `curl /api/health` → HTTP 200.
- Другие таблицы, схемы и роль `s2_editor` не затронуты.

## 4. Гипотезы, команды, факты и выводы

| Гипотеза | Команда / действие | Наблюдение | Вывод |
|---|---|---|---|
| Лишнее право у `s2_reader` | `\dp s2_lt.shipments` | `s2_reader=ar/labuser` | Подтверждено |
| Табличное право INSERT реально выдано | `BEGIN; SET ROLE s2_reader; INSERT ...; ROLLBACK;` | Ошибка на sequence `shipments_id_seq`, а не на таблице | Подтверждено: право `INSERT` на таблицу есть |
| Роль `s2_editor` не затронута | `SET ROLE s2_editor; SELECT/INSERT/UPDATE/DELETE` | Разрешённые операции работают, `DELETE` запрещён | Подтверждено |
| Другие объекты не затронуты | `\dp s2_lt.shipments` | Изменение только `INSERT` у `s2_reader` на одной таблице | Подтверждено |

## 5. Установленная причина и её доказательство

Причина: сценарий подготовки INC-02 выдал роли `s2_reader` избыточную привилегию `INSERT` на таблицу `s2_lt.shipments`:

```sql
GRANT INSERT ON s2_lt.shipments TO s2_reader;
## 6. Минимальное исправление и обоснование

Время исправления: Fri Dec 18 09:27:50 UTC 2026.

Выполнено:

    REVOKE INSERT ON s2_lt.shipments FROM s2_reader;

Обоснование: минимально возвращает матрицу S2-02 (читатель — только SELECT), не затрагивает роль s2_editor, схему, таблицу и данные, не требует пересоздания БД.

## 7. Повторные проверки разрешения и отказа, API, итог

- \dp s2_lt.shipments: s2_reader=r/labuser, s2_editor=arw/labuser.
- s2_reader: SELECT — 3 строки; INSERT с явным id=999 -> ERROR: permission denied for table shipments; ROLLBACK.
- s2_editor: SELECT — 3 строки; INSERT 0 1; UPDATE 1; DELETE -> ERROR: permission denied for table shipments; ROLLBACK.
- curl -i http://127.0.0.1:8080/api/health -> HTTP/1.1 200 OK, {"status":"ok","database":"connected","service":"pm01-tickets"}.
- Итог: политика доступа восстановлена, API и БД работают штатно, тестовые изменения отменены ROLLBACK.

## 8. Рекомендации и личный вклад каждого

### Профилактика

- После любых изменений прав проверять \dp и information_schema.role_table_grants.
- Не выдавать ролям только для чтения права INSERT/UPDATE/DELETE.
- Тестовые изменения данных выполнять только в транзакции с ROLLBACK.
- Учитывать разделение прав на таблицу и последовательность (serial/identity).

### Распределение ролей и личный вклад

- Координатор и общий отчёт (denkarmanov337-collab / danevic406): подготовил ветку sprint-02/incident-02, восстановил стенд LT-21, запустил --prepare, зафиксировал нарушение до исправления (09:22:05 UTC), выполнил минимальный REVOKE INSERT (09:27:50 UTC), провёл повторные проверки и curl /api/health (200 OK), составил общий отчёт reports/sprint-02/INC-02.md.
- S2-01 Linux/ACL: work/sprint-02/LT-21/linux.md, check-service.sh.
- S2-02 PostgreSQL: work/sprint-02/LT-21/roles.sql, db.md.
- S2-03 Сеть / Packet Tracer: work/sprint-02/LT-21/network.md, karmanov.pkt.
