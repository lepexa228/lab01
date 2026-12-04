# AppSec Lab01 — Git and GitHub

## Цель работы

Изучение системы контроля версий Git, сервиса GitHub, механизмов криптографической подписи коммитов и совместной разработки программного обеспечения.

## Содержание работы

- Настройка SSH, GPG и GitHub CLI.
- Создание и публикация подписанных коммитов.
- Работа с локальными и удалёнными ветками.
- Создание, обновление и слияние Pull Request.
- Разрешение конфликта с помощью rebase.
- Разработка CLI-приложения с использованием библиотеки Typer.

## Структура репозитория

```text
.
├── .gitignore
├── README.md
├── hello.py
└── requirements.txt
```

## Установка

```bash
git clone git@github.com:lepexa228/lab01.git
cd lab01

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Использование

Обычное приветствие:

```bash
python hello.py Alex
```

Формальное приветствие:

```bash
python hello.py Alex --lastname Osminin --formal
```

Получение справки:

```bash
python hello.py --help
```

## Pull Requests

- [PR #1 — Refactor greeting script](https://github.com/lepexa228/lab01/pull/1)
- [PR #2 — Improve code style](https://github.com/lepexa228/lab01/pull/2)

## Результаты

Оба Pull Request успешно объединены с веткой master. Конфликт между master и patch2 разрешён посредством rebase. Все девять коммитов, созданных на основном этапе лабораторной работы, имеют статус Verified.

[История коммитов](https://github.com/lepexa228/lab01/commits/master/)

## Отчёт

https://gist.github.com/lepexa228/55224637b5213dab049cdf8ed402adc5
