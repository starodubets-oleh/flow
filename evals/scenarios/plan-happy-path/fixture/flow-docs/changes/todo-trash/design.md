---
status: reviewed
size: "S"
surfaces: [library]
depth: "easy"
updated_at: "2026-12-08"
---

# Design — todo-trash

> **Inputs:** spec.md · flow-docs/areas/todos.md · flow-docs/glossary.md · explorer map · src/todos.js · package.json · README.md

## 1. Context and constraints

**Today**
- Весь продукт — один модуль `src/todos.js`: состояние в памяти (`todos` Map и счётчик `nextId`, `src/todos.js:2-3`), точки входа, UI и HTTP-слоя нет.
- `listTodos` фильтрует по владельцу и сортирует по `createdAt`, новые сверху (`src/todos.js:12-14`).
- `owned(ownerId, id)` — единственная проверка владельца; чужая и несуществующая задача дают одну ошибку `not found` (`src/todos.js:16-20`).
- `completeTodo` и `deleteTodo` идут через `owned`; `deleteTodo` уничтожает запись (`src/todos.js:22-29`).

**Constraints**
- JavaScript, ES modules, Node.js, без зависимостей (`package.json:5`); именованные экспорты.
- Ошибки — `throw new Error(...)` с текстом на английском; id — числовой автоинкремент (`src/todos.js:7-8`).
- Время берётся прямо из `Date.now()`, в миллисекундах (`src/todos.js:8`).
- Тесты — `node --test` (`package.json:6`); тестовых файлов пока нет. Миграций нет.
- Хранение только до перезапуска (spec §1, принятое ограничение). Предупреждения об этом не добавляется (spec §8, значение по умолчанию; UI в репозитории нет).

**External systems** — None.

**Current behaviour that changes**
- todos AC-04: подтверждённое удаление переносит задачу в корзину, а не уничтожает. Сигнатура `deleteTodo` не меняется; вызывающих внутри репозитория нет. Уже удалённые задачи не возвращаются — их записей не существует.

## 2. Solution strategy

**D1. Помечать удалённую задачу полем `deletedAt` в той же записи** — запись не переезжает, поэтому восстановление сохраняет название, статус, дату создания и место в списке, в том числе при совпадающих `createdAt` (AC-02: сортировка устойчива, порядок вставки в Map не меняется). Отклонено: отдельная Map для корзины — повторная вставка меняет порядок при совпадающих датах.

**D2. Уничтожать просроченные задачи при следующем обращении владельца к корзине** — срок соблюдается на каждом чтении и действии без фоновых процессов (spec §6, AC-04). Отклонено: периодический таймер — добавляет жизненный цикл в модуль синхронных функций. → [ADR-0001](adr/0001-destroy-expired-tasks-on-next-trash-access.md)

**D3. Расширить `owned` так, чтобы задача из корзины считалась отсутствующей для обычных операций** — одна точка проверки закрывает AC-05 для `completeTodo` и `deleteTodo` и не даёт сдвинуть отсчёт срока. Отклонено: проверка в каждой операции — легко пропустить в новой.

**D4. Отвечать на любое восстановление или удаление навсегда вне своей корзины одной ошибкой `not in trash`** — одна общая причина (AC-03), и чужая задача неотличима от несуществующей (AC-08). Отклонено: разные тексты по причинам — раскрывают существование задачи.

**D5. Оставить подтверждение на стороне вызывающего** — так уже устроено удаление в `deleteTodo`; в модуле нет интерфейса, где пользователь мог бы подтверждать (AC-01, AC-06, AC-07). Отклонено: обязательный флаг `confirmed` — флаг не доказывает, что пользователя спросили.

## 3. Building blocks

| Block | New / changed | Responsibility | Where (path) |
|---|---|---|---|
| Todos | changed | Хранит записи задач, проверяет владельца, ведёт список и корзину, уничтожает просроченное | `src/todos.js` |

Блок один: вызывающий код обращается к экспортам `Todos` напрямую и сам спрашивает у пользователя подтверждение. Данными владеет только `Todos`. Новые внутренние части — расширенная проверка `owned`, проверка «задача в моей корзине» и уничтожение просроченных — остаются в том же файле.

## 4. Runtime flows

В диаграммах «владелец» действует через вызывающий код, которого в репозитории нет. «Просроченная» — `Date.now() - deletedAt >= 30 * 24 * 60 * 60 * 1000`.

### Move to trash

```mermaid
sequenceDiagram
    actor O as владелец
    participant T as Todos
    O->>O: confirm deletion
    O->>T: delete task
    alt задача своя и в списке
        T->>T: mark task deleted now
        Note over T: persists Todo
        T-->>O: done
    else чужая, несуществующая или уже в корзине
        T-->>O: reject "not found"
    end
```

### View trash

```mermaid
sequenceDiagram
    actor O as владелец
    participant T as Todos
    O->>T: list trash
    T->>T: destroy caller's expired tasks
    Note over T: persists Todo
    T-->>O: caller's trashed tasks, recently deleted first (or empty list)
```

### Restore

```mermaid
sequenceDiagram
    actor O as владелец
    participant T as Todos
    O->>T: restore task
    T->>T: destroy caller's expired tasks
    Note over T: persists Todo
    alt задача в корзине вызывающего
        T->>T: clear deletion mark
        Note over T: persists Todo
        T-->>O: done
    else восстановлена, уничтожена, просрочена, чужая или несуществующая
        T-->>O: reject "not in trash"
    end
```

### Delete forever

```mermaid
sequenceDiagram
    actor O as владелец
    participant T as Todos
    O->>O: ask to confirm
    alt подтверждено
        O->>T: delete task forever
        T->>T: destroy caller's expired tasks
        Note over T: persists Todo
        alt задача в корзине вызывающего
            T->>T: destroy task
            Note over T: persists Todo
            T-->>O: done
        else нет в корзине вызывающего
            T-->>O: reject "not in trash"
        end
    else отказ
        O->>O: keep task, no call
    end
```

### Act on a trashed task

```mermaid
sequenceDiagram
    actor O as владелец
    participant T as Todos
    O->>T: complete or delete a trashed task
    T-->>O: reject "not found", nothing changes
```

Несколько действий над одной задачей выполняются по очереди (операции синхронны): первое меняет запись, следующие получают отказ.

### AC map

| AC | Flow / branch |
|---|---|
| AC-01 | Move to trash — happy path |
| AC-02 | Restore — happy path |
| AC-03 | Restore — `else` (нет в корзине) |
| AC-04 | View trash и Restore — уничтожение просроченных; повторное удаление в Move to trash ставит новую отметку |
| AC-05 | Act on a trashed task |
| AC-06 | Delete forever — подтверждено |
| AC-07 | Delete forever — отказ |
| AC-08 | View trash (только свои); Restore и Delete forever — отказ `not in trash` |

## 5. Data model

**Entities** — `Todo` (запись в `todos` Map):

| Field | Type | Constraints | Origin (AC / flow) |
|---|---|---|---|
| `deletedAt` | number, мс (как `createdAt`), необязательное | отсутствует — задача в списке; есть — в корзине; ставится только при переносе в корзину, удаляется при восстановлении | AC-01, AC-02, AC-04 · Move to trash, Restore · spec §6.1 |

Остальные поля не меняются. Предела на число задач в корзине нет (spec §8, значение по умолчанию).

**Indexes** — новых нет: действия по id используют ключ Map; список и корзина обходят все записи, как `listTodos` сегодня.

**Existing data** — переносить нечего: данные не переживают перезапуск, нужный для загрузки нового кода. Запись без `deletedAt` — обычная задача.

**Migration plan** — файлов миграций нет.
1. Добавить необязательное поле `deletedAt` и учитывать его в операциях. Обратимо: откат кода и перезапуск.

## 6. Interface contract

Экспорты `src/todos.js`. `createTodo` не меняется. `ownerId` передаёт вызывающий, как сегодня.

### listTodos
- **Shape:** `listTodos(ownerId)` — сигнатура прежняя
- **Input:** `ownerId`
- **Output:** задачи владельца без `deletedAt`, новые по `createdAt` сверху
- **Errors:** нет
- **Stories / ACs:** US-01 · AC-01, AC-02

### deleteTodo
- **Shape:** `deleteTodo(ownerId, id)` — сигнатура прежняя, поведение меняется: перенос в корзину
- **Input:** `ownerId`; `id` — числовой id задачи. Подтверждение получено вызывающим до вызова
- **Output:** нет; задаче ставится `deletedAt = Date.now()`
- **Errors:** чужая, несуществующая или уже в корзине → `Error('not found')`, ничего не меняется
- **Stories / ACs:** US-01 · AC-01, AC-04, AC-05

### completeTodo
- **Shape:** `completeTodo(ownerId, id)` — сигнатура прежняя
- **Input:** `ownerId`, `id`
- **Output:** нет; `done = true`
- **Errors:** чужая, несуществующая или в корзине → `Error('not found')`, ничего не меняется
- **Stories / ACs:** US-01 · AC-05

### listTrash
- **Shape:** `listTrash(ownerId)` — новый
- **Input:** `ownerId`
- **Output:** массив `{ id, title, deletedAt }` только этого владельца, недавно удалённые сверху; пустая корзина → `[]` (сообщение «корзина пуста» показывает вызывающий). Остаток срока не возвращается
- **Errors:** нет
- **Stories / ACs:** US-01 · AC-01, AC-04, AC-08

### restoreTodo
- **Shape:** `restoreTodo(ownerId, id)` — новый
- **Input:** `ownerId`, `id`
- **Output:** нет; `deletedAt` удаляется, `title`, `done`, `createdAt` прежние
- **Errors:** восстановлена, уничтожена, просрочена, чужая или несуществующая → `Error('not in trash')`, список не меняется
- **Stories / ACs:** US-01 · AC-02, AC-03, AC-04, AC-08

### purgeTodo
- **Shape:** `purgeTodo(ownerId, id)` — новый, удаление навсегда
- **Input:** `ownerId`, `id`. Подтверждение получено вызывающим; при отказе вызова нет
- **Output:** нет; запись уничтожена
- **Errors:** нет в корзине вызывающего (в том числе задача из списка, чужая, несуществующая, просроченная) → `Error('not in trash')`, задача не меняется
- **Stories / ACs:** US-02 · AC-06, AC-07, AC-08

## 7. Quality and security

| Requirement (spec ref) | How the design meets it | How it is verified |
|---|---|---|
| §6 Соблюдение срока: «после 30 суток с последнего удаления 0 задач видно в корзине или доступно для восстановления» | D2: просроченные уничтожаются до любого чтения или действия с корзиной; граница включительная (`>=`) | `node --test` с подменой `Date.now` через `mock.method`: чуть меньше 720 часов, ровно 720 часов (граница из spec AC-04), повторное удаление после восстановления |
| §6 Изоляция владельцев: «0 случаев доступа к чужой корзине» | `listTrash` фильтрует по `ownerId`; `restoreTodo` и `purgeTodo` проверяют владельца (D4) | тест на каждое действие: увидеть, восстановить, удалить навсегда |
| §6.1 доступ к чужой корзине | отказ `not in trash`, тот же, что для несуществующей задачи | тест сравнивает ответы для чужого и несуществующего id |
| §6.1 личный текст остаётся в корзине после удаления | `purgeTodo` уничтожает запись; просроченные уничтожаются по D2 | тест: после `purgeTodo` задачи нет ни в списке, ни в корзине, восстановление отклонено |
| §6.1 случайное «удалить навсегда» | отдельная операция `purgeTodo`, действует только на задачу из корзины; подтверждение спрашивает вызывающий (D5) | тест: `purgeTodo` задачи из списка отклоняется; само подтверждение в репозитории не проверяется (см. §8) |

## 8. Risks and open questions

| Risk | Severity (high/med/low) | Mitigation | Owner |
|---|---|---|---|
| Модуль не может гарантировать подтверждение (AC-07, §6.1): UI в репозитории нет | med | Записать требование в контракт; проверить при появлении вызывающего кода | Oleh |
| Просроченные задачи лежат в памяти, пока владелец не обратится к корзине или не будет перезапуска | low | Принято в ADR-0001 | Oleh |
| Метрика восстановлений (spec §7) не измерима: счётчика в коде нет и ни один AC его не требует | med | Открытый вопрос ниже | Oleh |
| Состояние модуля общее для всех тестов в одном файле | low | Свой `ownerId` в каждом тесте | /flow:build |

Вопросы spec §8 со сроком «before /flow:design» закрыты значениями по умолчанию: предупреждение о перезапуске — §1; предел корзины — §5; уничтожение по сроку — D2 и ADR-0001; содержимое корзины — §6 `listTrash`.

- [ ] Как считать восстановления за 30 дней (spec §7, §8)? Для ручной фиксации счёта нужен сам счётчик, а его нет ни в одном AC. Default now: счётчик не добавляется; если он нужен — сначала `/flow:spec todo-trash`. — owner: Oleh, due: before /flow:plan
