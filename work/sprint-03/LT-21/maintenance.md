# S3-02 · Обновление ПО и контроль целостности

- Компания / подразделение: LogiTrans / Склад №1
- Вариант: 2.1
- ID: LT-21

## 1. CVE и источник

- CVE-2026-92392 (HTTP/2 upload Use-After-Free, CWE-416, Severity: High).
- Источник: curl Security Advisory, 14 Oct 2026 — https://curl.se/docs/CVE-2026-92392.html
- Суть: при загрузке по HTTP/2 curl некорректно обрабатывает кадры RST_STREAM (HTTP_1_1_REQUIRED / REFUSED_STREAM), что ведёт к обращению к освобождённой памяти (use-after-free структуры Curl_easy); при определённых условиях возможно выполнение кода (RCE).
- Затронутые версии: curl 8.12.0 – 8.22.0.
- Исправлено в: curl 8.23.0.
- Меры: обновление до 8.23.0, установка патча вендора или отказ от HTTP/2.
- Применимость к стенду: установленная версия 8.5.0 не входит в уязвимый диапазон 8.12.0–8.22.0, поэтому обновление до 8.23.0 не требуется.

## 2. Проверка curl, обновлений и симуляция

Проверка версии на хосте Codespace:

    $ curl --version | head -n 2
    curl 8.5.0 (x86_64-pc-linux-gnu) libcurl/8.5.0 OpenSSL/3.0.13 zlib/1.3 brotli/1.1.0 zstd/1.5.5 libidn2/2.3.7 libpsl/0.21.2 libssh/0.10.6/openssl/zlib nghttp2/1.59.0 librtmp/2.3 OpenLDAP/2.6.10
    Release-Date: 2023-12-06, security patched: 8.5.0-2ubuntu10.16

Проверка кандидатов обновления:

    $ apt-cache policy curl
    curl:
      Installed: 8.5.0-2ubuntu10.16
      Candidate: 8.5.0-2ubuntu10.16
      Version table:
     *** 8.5.0-2ubuntu10.16 500
            500 http://archive.ubuntu.com/ubuntu noble-updates/main amd64 Packages
            500 http://security.ubuntu.com/ubuntu noble-security/main amd64 Packages
            100 /var/lib/dpkg/status
         8.5.0-2ubuntu10 500
            500 http://archive.ubuntu.com/ubuntu noble/main amd64 Packages

Симуляция обновления (режим -s, пакеты не меняются):

    $ sudo apt-get install --only-upgrade -s curl
    Reading package lists... Done
    Building dependency tree... Done
    Reading state information... Done
    curl is already the newest version (8.5.0-2ubuntu10.16).
    0 upgraded, 0 newly installed, 0 to remove and 164 not upgraded.

Проверка списка обновлений:

    $ apt list --upgradable 2>/dev/null | grep -i curl || echo "Обновлений curl нет"
    Обновлений curl нет

Проверка в контейнере app:

    $ docker compose exec -T app sh -c 'curl --version 2>/dev/null || echo "curl в контейнере app не установлен"'
    curl в контейнере app не установлен

Вывод: на хосте установлен curl 8.5.0 (пакет 8.5.0-2ubuntu10.16 с security-патчами Ubuntu). Эта версия ниже уязвимого диапазона CVE-2026-92392 (8.12.0–8.22.0), поэтому уязвимость к ней не применима. Симуляция apt показывает 0 обновлений — установлена последняя доступная версия; обновление до 8.23.0 в текущих репозиториях отсутствует и не требуется. В контейнере app (node:22-alpine) curl не установлен.

Проверка health:

    $ curl -i --max-time 10 http://127.0.0.1:8080/api/health
    HTTP/1.1 200 OK
    {"status":"ok","database":"connected","service":"pm01-tickets"}

## 3. Контроль целостности: исходный эталон

Создан work/sprint-03/LT-21/checksums.sha256:

    sha256sum nginx/default.conf compose.yaml app/server.mjs > work/sprint-03/LT-21/checksums.sha256

Проверка исходного эталона:

    sha256sum -c work/sprint-03/LT-21/checksums.sha256
    nginx/default.conf: OK
    compose.yaml: OK
    app/server.mjs: OK

## 4. Опыт с временной копией и двумя списками

- Временная копия: /tmp/server.mjs.bak
- Первый список: /tmp/checksums_copy.sha256
- Второй список после изменения: /tmp/checksums_copy_changed.sha256

diff двух списков показывает разные хеши.
Проверка исходного эталона по изменённому файлу: app/server.mjs: FAILED.
Проверка второго учебного списка: /tmp/server.mjs.bak: OK.
После опыта оригинал app/server.mjs восстановлен, исходный эталон не перезаписывался.

## 5. Вывод

Проверены версия curl (8.5.0-2ubuntu10.16), доступные обновления и симуляция apt (0 upgraded), отсутствие curl в контейнере app, разобрана CVE-2026-92392 и её применимость: установленная версия 8.5.0 не входит в уязвимый диапазон 8.12.0–8.22.0, обновление до 8.23.0 не требуется. Все три исходных хеша проверяются (OK), опыт с копией и двумя списками зафиксирован. /api/health → 200 OK.