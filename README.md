# 🏗 Assistant AI  
## Architecture & Engineering Overview

AI Systems Engineer — интеллектуальная система расчёта строительных материалов с использованием LLM (LlamaIndex + OpenAI) и строгим разделением бизнес-логики и AI-слоя.

Проект реализован с применением принципов Clean Architecture и ориентирован на масштабируемость и production-использование.

---

# 🧱 Архитектурный стиль

- Clean Architecture
- Layered Architecture
- Tool-based LLM Orchestration
- Domain-driven separation

---


# 📂 Структура проекта

* `assistant_ai/models/` — ORM‑модели;
* `assistant_ai/repositories/` — доступ к данным;
* `assistant_ai/core/` — бизнес‑логика;
* `assistant_ai/services/` — оркестрация use‑case;
* `assistant_ai/application/` — LLM‑слой;
* `assistant_ai/infrastructure/` — внешние интеграции;
* `assistant_ai/api/` — Telegram‑интерфейс;
* `assistant_ai/knowledge/` — Excel и RAG‑источники.
---

# 🔧 Tool-Based Design

Система использует инструментальный подход.

### calculate_material_tool
- Делегирует расчёт в calculation_service
- Возвращает финальный результат
- LLM не модифицирует вывод

### warehouse_tool
- Проверяет остатки материалов

### rag_tool
- Выполняет поиск по нормативным документам
- Использует embeddings

---

# 🧠 Слои системы

## 1️⃣ Domain Layer (core)

Содержит:
- Расчёт формул
- Валидацию параметров
- Логику склада

Не зависит от:
- LLM
- Telegram
- API
- Инфраструктуры

Является полностью чистым слоем.

---

## 2️⃣ Data Layer

### Models
SQLAlchemy ORM сущности.

### Repositories
Инкапсулируют доступ к базе данных.

Преимущества:
- Изоляция SQL
- Упрощённое тестирование
- Возможность смены БД

---

## 3️⃣ Service Layer

Оркестрация сценариев:

- Вызывает repositories
- Использует core engines
- Возвращает готовый результат

LLM не имеет прямого доступа к доменному слою.

---

## 4️⃣ LLM Layer

LLM используется как:

- Интерпретатор естественного языка
- Router для инструментов
- Decision layer

LLM не:
- Выполняет расчёты
- Работает напрямую с БД
- Содержит бизнес-логику

---

# 📊 Excel Import Subsystem

Реализован механизм auto-upsert:

- При совпадении бизнес-ключа → UPDATE
- При отсутствии записи → INSERT
- Повторный импорт не создаёт дубликатов

Поддерживает:
- Связанные таблицы
- JSON поля
- Массовую загрузку

---

# 🔄 Sequence Flow

1. **User (Telegram)**  
2. **LLM Agent**
3. **Tool Selection**
4. **Service Layer**
5. **Core Engine**
6. **Repository**
7. **Database**
8. **Response**

---

# 🧩 RAG Подсистема

Источник данных:
* `knowledge/documents/`

Используется для:
- Информационных запросов
- Нормативных ссылок
- Объяснений технологий

Не участвует в расчётах.
