# Первый каталог Letenkov I/O

Срез от 24 декабря 2026 года. Владелец согласовал первую очередь, статусы и размещение демо CRM в карточке AI Business UI. Резерв в каталог не входит.

| Владелец | Публичные | Форки | Вне форков |
| --- | ---: | ---: | ---: |
| [letenkov-io](https://github.com/orgs/letenkov-io/repositories) | 222 | 217 | 5 |
| [letenkov](https://github.com/letenkov?tab=repositories) | 274 | 240 | 34 |
| Всего | 496 | 457 | 39 |

Источник — все страницы GitHub REST `GET /users/{owner}/repos?type=owner&per_page=100` с фильтром публичной видимости. Среди пяти репозиториев организации два служебных, остальные — community, discussions и website. Для первого выпуска выбраны проекты с описанным сценарием использования и доступными инструкциями. Форки требуют отдельной проверки вклада и ссылки на исходный проект.

## Первая очередь

| Проект и README | Сценарий | Категория | Предлагаемая зрелость | GitHub Release |
| --- | --- | --- | --- | --- |
| [Threads MCP Spring AI](https://github.com/letenkov/threads-mcp-spring-ai#readme) | Читать публикации и обсуждения, смотреть метрики одного аккаунта Threads из MCP-клиента. Запись включается отдельно. | ai-mcp | Preview | [v0.3.0](https://github.com/letenkov/threads-mcp-spring-ai/releases/tag/v0.3.0) |
| [AI Business UI](https://github.com/letenkov/ai-business-ui#readme) | Собирать интерфейсы на React и TypeScript из 17 компонентов. Есть инструкции по установке и примеры приложений. | developer-experience | Stable | [v1.0.0](https://github.com/letenkov/ai-business-ui/releases/tag/v1.0.0) |
| [AI Revenue Recovery](https://github.com/letenkov/ai-revenue-recovery-starter#readme) | Сверять услуги со счетами и проверять расхождения по строкам CSV и условиям договора. В разработке демоверсия. | data-engineering | Experimental | Нет |

В карточку AI Business UI включить [демо CRM](https://letenkov.github.io/ai-business-ui-demo-crm/) как пример поиска и просмотра карточки клиента. [README](https://github.com/letenkov/ai-business-ui-demo-crm#readme) и [релиз v1.0.0](https://github.com/letenkov/ai-business-ui-demo-crm/releases/tag/v1.0.0) относятся к отдельному приложению.

## Резерв

| Проект и README | Сценарий | Категория | Предлагаемая зрелость |
| --- | --- | --- | --- |
| [AI Decision Memory](https://github.com/letenkov/ai-decision-memory-starter#readme) | Восстанавливать аргументы решений, сопоставлять ожидания с наблюдениями и искать похожие случаи. | ai-mcp | Experimental |
| [AI Engineering Skills](https://github.com/letenkov/ai-engineering-skills#readme) | Применять 16 навыков Codex при разработке Java-сервисов с LLM. | developer-experience | Preview |
| [MailLens](https://github.com/letenkov/maillens#readme) | Разбирать архивы Gmail Takeout локально с помощью SQLite и Ollama. MVP в разработке. | ai-mcp | Experimental |

У всех семи проверены публичная видимость, отсутствие отметки о форке, README и сведения GitHub Releases. У резервных проектов опубликованных релизов нет. Номера версий в README могут отличаться от списка релизов. Работоспособность приложений и демо в рамках отбора не проверялась.

Для трёх основных записей согласовано `source_kind: original`. Зрелость — редакционная оценка сценария и документации, без гарантий пригодности к промышленной эксплуатации.
