# S2-01 Отчет по Linux (Вариант 2.1, LT-21)

## 1. Настройка ресурса
- **Файл:** `/opt/pm01-s2/status.txt`
- **Содержимое:** `unit=LT-21`
- **Владелец:** `s2operator`
- **Группа:** `s2readers`
- **Базовые права:** `640`

## 2. Матрица прав доступа и этапы (ACL)
| Этап | Пользователь / Роль | Команда проверки | Ожидаемый результат | Фактический результат |
| :--- | :--- | :--- | :--- | :--- |
| **1. Базовые права** | `s2operator` (владелец) | `sudo runuser -u s2operator -- cat /opt/pm01-s2/status.txt` | **Разрешено** (чтение) | `unit=LT-21` |
| **1. Базовые права** | `s2guest` (другой) | `sudo runuser -u s2guest -- cat /opt/pm01-s2/status.txt` | **Отказ** | `Permission denied` |
| **2. Выдача ACL** | `s2guest` (ACL) | `sudo setfacl -m u:s2guest:r /opt/...`<br>`sudo runuser -u s2guest -- cat /opt/...` | **Разрешено** | `unit=LT-21` |
| **3. Отзыв ACL** | `s2guest` (ACL) | `sudo setfacl -x u:s2guest /opt/...`<br>`sudo runuser -u s2guest -- cat /opt/...` | **Отказ** | `Permission denied` |
