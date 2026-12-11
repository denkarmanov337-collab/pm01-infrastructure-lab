# S2-01 Отчет по Linux (Вариант 2.1, LT-21)

## 1. Настройка ресурса
- **Файл:** `/opt/pm01-s2/status.txt`
- **Содержимое:** `unit=LT-21`
- **Владелец:** `s2operator`
- **Группа:** `s2readers`
- **Права:** `640` (владелец: чтение/запись, группа: чтение, остальные: нет доступа)

## 2. Матрица прав доступа
| Пользователь / Роль | Команда проверки | Ожидаемый результат | Фактический результат |
| :--- | :--- | :--- | :--- |
| `s2operator` (владелец) | `sudo runuser -u s2operator -- cat /opt/pm01-s2/status.txt` | **Разрешено** (чтение) | `unit=LT-21` |
| `s2operator` (владелец) | `sudo runuser -u s2operator -- sh -c 'echo "test" >> /opt/pm01-s2/status.txt'` | **Разрешено** (запись) | Успешно |
| `s2guest` (другой) | `sudo runuser -u s2guest -- cat /opt/pm01-s2/status.txt` | **Отказ** | `Permission denied` |
