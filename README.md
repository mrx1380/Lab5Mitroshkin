# Лабораторная работа № 5. CI/CD

Митрошкин Андрей Александрович, УБВТ2301

## Тесты

В каталоге проекта с Python 3.12 выполните команды

```bash
python -m pip install -r requirements-test.txt
python -m pytest tests/
```

## Запуск приложения

```bash
docker build -t my-app:lr5 .
docker run --rm -p 127.0.0.1:18095:8080 my-app:lr5
```

Документация API открывается по адресу http://127.0.0.1:18095/docs.
Записи хранятся в памяти до перезапуска приложения.

Для создания пользователя в другом терминале выполните команду из каталога проекта.

```bash
curl -H 'Content-Type: application/json' -d @user.json http://127.0.0.1:18095/api/v1/user
```

## GitHub Actions

При отправке изменений в любую ветку запускаются пять тестов API.
После успешной проверки main собирается образ из проверенного коммита.
Для публикации в Docker Hub используются переменная DOCKERHUB_USERNAME
и секрет DOCKERHUB_TOKEN с правом записи в репозиторий my-app.

## Запуск образа из Docker Hub

```bash
docker pull liki1380/my-app:latest
docker run --rm -p 127.0.0.1:18098:8080 liki1380/my-app:latest
```

Документация API доступна по адресу http://127.0.0.1:18098/docs.
