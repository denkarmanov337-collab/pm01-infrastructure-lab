# INC-03 · Отчёт команды

Компания / вариант командного стенда / ветка / время и часовой пояс:
LogiTrans / 2.1 / sprint-03/incident-03 / 23 Dec 2026, UTC (проверки 10:08–10:18 GMT)

Где хранится чистая копия и когда записали полный ID из commit.txt:
$HOME/INC-03-trusted, ID: 8a993b5cbf094df4636fe2b87f401e2c258a860, зафиксирован 23 Dec 2026 08:18 UTC

Как сверили её с выбранным вариантом:
Сценарий подготовил baseline-коммит INC-03 training baseline, эталон выгружен через git archive HEAD nginx/default.conf compose.yaml app/server.mjs checksums.sha256; sha256sum -c "$trusted/checksums.sha256" — OK.

## 1. HTTP при работающей БД

| Метод и путь | До: время, статус, существенный ответ | После: время, статус, существенный ответ |
|---|---|---|
| GET /api/health | 10:09:09 GMT, 200, {"status":"ok","database":"connected","service":"pm01-tickets"} | 10:17:00 GMT, 200, {"status":"ok","database":"connected","service":"pm01-tickets"} |
| GET /api/tickets | 10:09:40 GMT, 200, {"count":0,"tickets":[]} | 10:17:00 GMT, 200, {"count":0,"tickets":[]} |
| GET /s3-audit/ | до восстановления отдавал листинг (autoindex on), запись в access-журнале отсутствовала | 10:17:05 GMT, 403 Forbidden |
| GET /s3-audit/sample.txt | 200, Synthetic training document. No confidential data., запись в журнале отсутствовала | 10:17:10 GMT, 200, тот же текст; запись в журнале есть |

## 2. Независимая диагностика БД

| Этап | Состояние db и подтверждение | Health | Tickets |
|---|---|---|---|
| До, доступна | db Up (healthy) | 200, connected | 200, {"count":0,"tickets":[]} |
| До, остановлена | db Stopped/Exited | 200, database":"connected" (некорректно) | 502 Bad Gateway |
| До, восстановлена | db Up (healthy) | 200, connected | 200 |
| После, доступна | db Up (healthy) | 200, connected | 200 |
| После, остановлена | db Exited | 502 Bad Gateway | 502 Bad Gateway |
| После, восстановлена | db Up (healthy) | 200, connected | 200 |

## 3. Журнал

Интервал: 23 Dec 2026 10:08–10:18 GMT. Команды:
docker compose logs --since 15m nginx 2>&1, grep -E "s3-audit|/api/health".

Положительный контроль: GET /api/health присутствует в логе (200).
До восстановления запросы к /s3-audit/ и /s3-audit/sample.txt в access-журнале отсутствовали (access_log off в блоке location).
После восстановления в логе есть GET /s3-audit/ (403), GET /s3-audit/sample.txt (200), запись directory index ... is forbidden, а также GET /api/health 200 и 502 при остановленной БД.

## 4. Целостность

Доверенный источник: $HOME/INC-03-trusted, commit 8a993b5cbf094df4636fe2b87f401e2c258a860.

До восстановления: локальный checksums.sha256 соответствовал сломанному состоянию, независимая проверка sha256sum -c "$trusted/checksums.sha256" — FAILED; diff показывал расхождения по nginx/default.conf и app/server.mjs.

После восстановления:
sha256sum -c checksums.sha256 — OK;
sha256sum -c "$trusted/checksums.sha256" — OK;
diff -u "$trusted/checksums.sha256" checksums.sha256 — пусто.

## 5. Причины, последствия и восстановление

Выявленные расхождения:
- nginx/default.conf: в блоке location /s3-audit/ было autoindex on (листинг каталога вместо 403) и access_log off (обращения не попадали в журнал);
- app/server.mjs: удалена проверка await pool.query('SELECT 1') в health, из-за чего health возвращал connected при остановленной БД.

Восстановление: файлы nginx/default.conf, app/server.mjs, checksums.sha256 скопированы из $HOME/INC-03-trusted; docker compose exec nginx nginx -t — успешно; node --check app/server.mjs — успешно; docker compose up -d --build --no-deps app; docker compose exec nginx nginx -s reload.

Итог: health/tickets 200 при готовой БД; при остановленной БД health 502; /s3-audit/ 403, sample.txt 200, обращения в журнале; хеши совпадают с независимым эталоном.

Ссылка на коммит исправления: (подставить после коммита)

## 6. Вклад участников

| Участник / код | Роль | Конкретный вклад и доказательство |
|---|---|---|
| @danevic406 | расследование и восстановление | Сняты HTTP-проверки, журнал, опыт с БД, выполнено восстановление из эталона, подготовлен отчёт |
