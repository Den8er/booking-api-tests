# Concurrent bookings · Конкурентное бронирование

**Risk / Риск** — A read-before-write availability check lets two requests see the same free slot. / При раздельной проверке и записи два запроса могут одновременно увидеть свободный слот.

**Regression experiment / Эксперимент** — On an isolated copy remove the UNIQUE constraint on the normalized slot column. Run `python -m pytest -k simultaneous` against a fresh database. The assertion expects [201, 409]. Two successful inserts return [201, 201]. / В изолированной копии удалите UNIQUE у нормализованного слота. Запустите тест на свежей базе. Вместо ожидаемых [201, 409] обе записи возвращают 201.

**Fix / Исправление** — Make the UTC slot unique in SQLite and map the losing insert to HTTP 409. Cancellation deletes the reservation and releases the slot. / Ограничение уникальности в SQLite защищает UTC-слот. Конфликт возвращает HTTP 409. Отмена освобождает время.

**Scope / Границы** — One calendar with fixed 30-minute appointments, an injected UTC clock and a temporary database per test. / Один календарь, интервалы по 30 минут, фиксированные часы UTC и временная БД для каждого теста.
