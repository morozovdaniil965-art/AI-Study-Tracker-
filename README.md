AiStudyTracker

AiStudyTracker — учебный проект для работы с учебными материалами и отслеживания прогресса обучения.

Требования:

Для работы проекта необходимы:

Python 3.12+
Django 6.1.1
Git
Установка и запуск
Клонировать репозиторий:

git clone https://github.com/morozovdaniil965-art/AI-Study-Tracker-.git

cd AI-Study-Tracker-

Создать виртуальное окружение:

python -m venv .venv

Активировать виртуальное окружение.

Для Windows PowerShell:

.venv\Scripts\Activate.ps1

Для Windows CMD:

.venv\Scripts\activate

Для macOS и Linux:

source .venv/bin/activate

Установить зависимости проекта:

pip install -r requirements.txt

В `requirements.txt` включён Pillow: он нужен Django для проверки и обработки полей `ImageField`.

Создать локальный файл `.env` с секретным ключом. Сгенерируйте ключ командой:

```bash
python -c "from pathlib import Path; import secrets; p=Path('.env'); p.exists() or p.write_text('SECRET_KEY=' + secrets.token_urlsafe(50) + '\\n')"
```

Команда создаст `.env` в корне проекта, только если файла ещё нет. Не добавляйте `.env` и его содержимое в Git: файл уже указан в `.gitignore`. В GitHub Codespaces ключ для разработки создаётся автоматически при первоначальной настройке контейнера.

Применить миграции базы данных:

python manage.py migrate

Запустить сервер разработки:

python manage.py runserver

После запуска проект доступен по адресу:

http://127.0.0.1:8000/index/

В GitHub Codespaces откройте forwarded URL порта `8000`, затем перейдите на `/index/` (например, `https://<forwarded-url>/index/`).

## Запуск в GitHub Codespaces

1. Отправьте ветку проекта на GitHub и создайте Codespace для этой ветки.
2. При первом создании Codespace конфигурация `.devcontainer/devcontainer.json` установит зависимости, создаст локальный `.env` со случайным ключом для разработки и применит миграции.
3. Запустите Django-сервер в терминале Codespace:

   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```

4. Откройте вкладку **Ports** и перейдите по forwarded URL для порта `8000`. Чтобы преподаватель мог открыть сайт, установите для порта видимость **Public** и передайте ему URL.
5. В открывшемся адресе добавьте `/index/` в конец и перейдите по нему. Например: `https://<forwarded-url>/index/`. Главная страница проекта доступна по маршруту `/index/`; корневой маршрут `/` не настроен.

Codespaces используется для демонстрационного запуска: сервер доступен, пока Codespace запущен. Для постоянного публичного размещения нужен отдельный хостинг.

Технологии
Python
Django
HTML
CSS
JavaScript
Bootstrap
PostgreSQL
Git
GitHub
О проекте

Проект находится на начальном этапе разработки. На данном этапе подготовлена базовая структура Django-проекта и выполняется настройка Git и GitHub.

ФИО: Морозов Даниил Денисович
