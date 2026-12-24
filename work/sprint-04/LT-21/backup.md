# S4-01 | LogiTrans 2.1 | LT-21

## 1. Стенд и контрольная заявка

- Компания / вариант / код: LogiTrans / 2.1 / LT-21
- ID заявки: 4
- unit_code: LT-21
- title: Backup test LT-21
- status: open
- API и SQL совпали по id, unit_code, title, status

## 2. Время UTC и состав копий

- Время начала копирования: 2026-12-23 11:24:13 UTC
- Каталог копии: /home/codespace/pm04.hiGta
- labdb.dump — pg_dump -Fc labdb
- config.tar.gz — compose.yaml, nginx/default.conf
- Размер дампа: 6.7K

## 3. Проверка содержимого

- pg_restore -l: есть строка TABLE DATA public tickets
- tar -tzf: compose.yaml, nginx/default.conf
- diff compose.yaml и nginx/default.conf: совпали (вывод пустой)

## 4. SHA-256 и вывод

- sha256sum -c checksums.sha256:
  labdb.dump: OK
  config.tar.gz: OK
- Копия хранится в /home/codespace/pm04.hiGta
- Перед возвратом в работу необходимо пробное восстановление в отдельную БД и сверка контрольной заявки по API и SQL
