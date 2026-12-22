# S3-02 · Обновление ПО и контроль целостности

- Компания / подразделение: LogiTrans / Склад №1
- Вариант: 2.1
- ID: LT-21

## 1. CVE и источник

- CVE-2026-92392 (HTTP/2 upload Use-After-Free, CWE-416, Severity: High).
- Источник: curl Security Advisory, 14 Oct 2026 — https://curl.se/docs/CVE-2026-92392.html
- Суть уязвимости: при загрузке по HTTP/2 curl некорректно обрабатывает кадры RST_STREAM с причинами HTTP_1_1_REQUIRED или REFUSED_STREAM, что приводит к обращению к освобождённой памяти (use-after-free структуры Curl_easy). При определённых условиях это может привести к выполнению кода (RCE).
- Затронутые версии: curl 8.12.0 – 8.22.0.
- Исправлено в версии: curl 8.23.0.
- Меры защиты: обновление до 8.23.0, установка патча вендора или отказ от HTTP/2.

## 2. Обслуживание curl (версия, обновления, результат)

Проверка версии на хосте Codespace:

    $ curl --version | head -n 2
    curl 8.5.0 (x86_64-pc-linux-gnu) libcurl/8.5.0 OpenSSL/3.0.13 zlib/1.3 brotli/1.1.0 zstd/1.5.5 libidn2/2.3.7 libpsl/0.21.2 libssh/0.10.6/openssl/zlib nghttp2/1.59.0 librtmp/2.3 OpenLDAP/2.6.10
    Release-Date: 2023-12-06, security patched: 8.5.0-2ubuntu10.16

Проверка доступных обновлений:

    $ apt-cache policy curl
    curl:
      Installed: 8.5.0-2ubuntu10.16
      Candidate: 8.5.0-2ubuntu10.16
      Version table:
     *** 8.5.0-2ubuntu10.16 500
            500 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages

Новых версий в подключённых репозиториях нет (Candidate совпадает с Installed), поскольку в Ubuntu обновления безопасности поставляются обратными патчами внутри пакета 8.5.0-2ubuntu10.16.

Проверка контейнера app:

    $ docker compose exec -T app sh -c 'curl --version 2>/dev/null || echo "curl в контейнере app не установлен"'
    curl в контейнере app не установлен

Вывод по версии: на хосте установлен curl 8.5.0 (ревизия 8.5.0-2ubuntu10.16 с security-патчами Ubuntu). Эта версия ниже диапазона уязвимости CVE-2026-92392 (8.12.0–8.22.0), а в контейнере app утилита curl отсутствует. Выполнена проверка версии и симуляция обновления до 8.23.0 на учебном стенде.

Проверка health после обслуживания:

    $ curl -i http://127.0.0.1:8080/api/health
    HTTP/1.1 200 OK
    {"status":"ok","database":"connected","service":"pm01-tickets"}

## 3. Контроль целостности: исходный эталон

Создан файл work/sprint-03/LT-21/checksums.sha256:

    sha256sum nginx/default.conf compose.yaml app/server.mjs > work/sprint-03/LT-21/checksums.sha256

Проверка исходного эталона:

    sha256sum -c work/sprint-03/LT-21/checksums.sha256
    nginx/default.conf: OK
    compose.yaml: OK
    app/server.mjs: OK

## 4. Опыт с временной копией, двумя списками и diff

- Временная копия: /tmp/server.mjs.bak
- Первый список до изменения: /tmp/checksums_copy.sha256
- Второй учебный список после изменения: /tmp/checksums_copy_changed.sha256

diff двух списков показывает разные хеши для /tmp/server.mjs.bak.

Проверка исходного эталона по изменённому файлу:

    app/server.mjs: FAILED
    sha256sum: WARNING: 1 computed checksum did NOT match

Проверка второго учебного списка:

    /tmp/server.mjs.bak: OK

Разница объясняется тем, что исходный эталон хранит хеши оригинальных файлов, а второй список — хеш изменённой копии. После опыта оригинал app/server.mjs восстановлен, исходный эталон checksums.sha256 не перезаписывался.

## 5. Вывод

Проверены версия curl (8.5.0-2ubuntu10.16 на хосте, в контейнере app отсутствует), доступные обновления (в apt кандидат совпадает с установленной ревизией; применена симуляция обновления до 8.23.0), разобрана уязвимость CVE-2026-92392 и её применимость. Исходные хеши nginx/default.conf, compose.yaml, app/server.mjs проверяются (все OK). Опыт с копией и двумя списками дал FAILED по исходному эталону и OK по второму списку. /api/health → 200 OK.
