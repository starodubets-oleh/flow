# flow

Личный плагин для Claude Code: ведёт фичу от идеи до PR через документы на диске.
Решения и мотивация — в [docs/idea-brief.md](docs/idea-brief.md).

## Принципы

1. **Состояние на диске, а не в контексте.** Каждая команда перечитывает входы из файлов,
   поэтому между командами можно делать `/clear` — Claude меньше галлюцинирует.
2. **Независимая проверка.** Критику и поиск неоднозначностей делают субагенты с чистым
   контекстом: они не видели диалога и читают документ с диска.
3. **Пиши сразу, коммить в конце.** Каждый решённый раздел сразу ложится на диск; в конце
   команды — самопроверка, затем один коммит на документ, затем блок «что дальше».
4. **Глубина настраивается** (easy / medium / hard) — меняется число вопросов, но не полнота.

## Команды

| Команда | Что делает | Статус |
|---|---|---|
| `/flow:spec [<slug> \| идея]` | идея → проверенная спека (`spec.md`) | ✅ v0.1 |
| `/flow:design [<slug>]` | архитектура, потоки, данные, контракт + ADR (`design.md`, `adr/`) | ✅ v0.2 |
| `/flow:plan [<slug>]` | задачи с зависимостями и тест-план (`tasks.json` + `tasks.md`) | ✅ v0.2 |
| `/flow:build [<slug>]` | реализация через TDD в ветке `flow/<slug>`: тест → код → проверки → коммит на задачу | ✅ v0.3 |
| `/flow:ship [<slug>]` | ревью по всем критериям, живая проверка, вливание в `areas/`, архив, PR | ✅ v0.3 |

Слаг можно не указывать: `spec` предложит его по идее, остальные команды предложат изменения, которые сейчас в работе.

Над фичами (план): `interview`, `survey`/`scaffold`, `roadmap`. Утилиты (план): `fix`, `glossary`, `adr`, `config`.

## Установка

Проверить из рабочей копии, без установки:

```bash
claude --plugin-dir ~/Documents/flow
```

Установить постоянно (внутри Claude Code):

```text
/plugin marketplace add ~/Documents/flow
/plugin install flow@flow
```

## Устройство

```
.claude-plugin/   plugin.json + marketplace.json
skills/_shared/   общие правила: dialogue · artifacts · settings · agents
skills/<cmd>/     SKILL.md (основа, ≤160 строк) + references/ (детали) + templates/ (шаблоны документов) + scripts/
agents/           субагенты с чистым контекстом: critic, devils-advocate, researcher, strategist, analyst, explorer,
                  test-author, implementer, reviewer
scripts/          validate.py — структурный валидатор
evals/            поведенческие тесты: headless-прогон + LLM-судья (см. evals/README.md)
```

Настройки проекта создаются при первом запуске в `.claude/flow.local.md` (в git не попадают).
`/flow:plan` проверяет граф задач скриптом на Node.js; без Node те же проверки делаются вручную.

## Документы в вашем проекте

Flow правит код проекта на его обычных местах; в `flow-docs/` (в git) лежат только документы:

```
flow-docs/
  glossary.md, architecture-map.md   общее: термины и карта кода
  areas/<область>.md                 текущая правда: какие истории и AC действуют сейчас
  changes/<slug>/                    изменение в работе: spec.md, design.md, adr/, tasks.json + tasks.md
  changes/archive/                   отгруженные изменения — история
```

Команды читают только текущее изменение и 1–2 затронутые области — контекст маленький и актуальный.
На `/flow:ship` изменение вливается в `areas/` и уходит в архив.
Первая команда добавляет в `CLAUDE.md` проекта короткий раздел про `flow-docs/`, чтобы и обычные сессии Claude читали текущую правду из `areas/`.

## Разработка

```bash
python3 scripts/validate.py
```

```bash
./evals/run.sh spec-happy-path
```

## Лицензия

[MIT](LICENSE).
