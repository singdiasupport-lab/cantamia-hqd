# Cantamía HQ

Рабочее место Claude-координатора проекта **Cantamía** (региональная версия SingDia для Мексики и Испании): планы, финмодель, задачи команды, заметки и скрипты аналитики.

Здесь нет кода продукта. Код живёт в репозиториях-источниках ниже, а сюда попадают решения, цифры и то, что Claude делает между ними.

## Структура

| Папка | Что внутри |
|---|---|
| [`plan/`](plan/) | Планы по периодам. Текущий: [план на 4 недели, 8 декабря – 3 января](plan/2026-12-plan-4-weeks.md) |
| [`finance/`](finance/) | [Финмодель](finance/model.md) (CAC, маржа, LTV по рынкам) и [бюджет](finance/budget.md) |
| [`team/`](team/) | [Роли, загрузка и ритм работы](team/roles.md), [варианты условий для Кристофера](team/christopher-offer.md) |
| [`tasks/`](tasks/) | [Задачи Claude](tasks/claude.md), [задачи команды по неделям](tasks/team.md), [решения за Максимом](tasks/decisions.md), [задачи из чата](tasks/items/) |
| [`notes/`](notes/) | Заметки и открытые вопросы, например [дубайская компания и платежи](notes/dubai-company.md) |
| [`reports/`](reports/) | Еженедельные отчёты по понедельникам: `YYYY-MM-DD-weekly.md`; [сводки чата](reports/chat/) |
| [`bot/`](bot/) | [Telegram-бот Cantamía](bot/README.md): Claude в командном чате, сводки и задачи |
| [`scripts/analytics/`](scripts/analytics/) | Скрипты выгрузки и расчёта метрик (воронка, CAC, LTV) |
| [`sources/`](sources/) | Выгрузки и снапшоты данных (без персональных данных пользователей) |
| [`intel/`](intel/) | Рабочая база знаний Claude: [конкуренты по 20 параметрам](intel/competitors/landscape.md), [журнал ниши](intel/news/journal.md), еженедельные дайджесты. Читать перед решениями по ценам, офферу и креативам |

## Источники данных

| Репозиторий | Что это | Как используем |
|---|---|---|
| `singdiasupport-lab/singdia-es` | Cantamía: cantamia.com (MX) и es.cantamia.com (ES) | Основной продукт: лендинги, трекинг, оплата |
| `singdiasupport-lab/singdia-pro` | SingDia (upstream для Cantamía) | Общая логика, метрики из `METRICS.md` |
| `Everyonesing/singdia-web` | Веб SingDia | Сверка общего кода |
| `singdiasupport-lab/singdia-android-app` | Android-приложение SingDia Studio | Решение «нужна ли Cantamía в приложении» |

Исходный план с комментариями команды: [Claude Doc «Cantamía: команда, роли и план на 4 недели»](https://claude.ai/artifact/RpYh9YxNnR4qKPy7SrR6Fy).

## Правила

1. Цифры в финмодели обновляются каждый понедельник по фактическим данным; старые значения не удаляем, а переносим в отчёт недели.
2. Персональные данные пользователей, ключи и токены сюда не коммитим. В `sources/` только агрегаты.
3. Изменения на проде делаются только после «ок» Максима и только в репозиториях продукта.
4. Решения фиксируем в [`tasks/decisions.md`](tasks/decisions.md) с датой.
