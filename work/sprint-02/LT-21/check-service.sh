#!/bin/bash
# Скрипт проверки сервиса (Вариант 2.1, LT-21)
URL="${1:-http://127.0.0.1:8080/variants/LT-21/}"
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" "$URL")

if [ "$HTTP_CODE" -eq 200 ]; then
    echo "OK: $URL вернул 200"
    exit 0
else
    echo "ERROR: $URL вернул $HTTP_CODE"
    exit 1
fi
