# Лабораторна робота 9. Docker-безпека цифрового деканату

## Мета

Створити Dockerfile для API цифрового деканату, запустити контейнер без root-користувача, обмежити ресурси контейнера та виконати базовий аналіз вразливостей Docker-образу.

## Структура проєкту

```text
lab9-docker-security/
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── src/
│   └── app.py
├── scripts/
│   ├── build.ps1
│   ├── run-limited.ps1
│   ├── scan-docker-scout.ps1
│   └── scan-trivy.ps1
└── README.md
```

## 1. Збірка Docker-образу

```powershell
docker build -t digital-dekanat-api:lab9 .
```

## 2. Запуск контейнера без root

У Dockerfile створено окремого користувача `appuser`, а запуск застосунку виконується через директиву:

```dockerfile
USER appuser
```

Перевірка користувача всередині контейнера:

```powershell
docker run --rm digital-dekanat-api:lab9 whoami
```

Очікуваний результат:

```text
appuser
```

## 3. Запуск з обмеженням ресурсів

```powershell
docker run --rm -p 5000:5000 --memory="256m" --cpus="1" digital-dekanat-api:lab9
```

Після запуску API буде доступне за адресою:

```text
http://localhost:5000
```

Перевірка:

```powershell
curl http://localhost:5000/health
```

## 4. Аналіз вразливостей образу

### Варіант 1: Docker Scout

```powershell
docker scout cves digital-dekanat-api:lab9
```

### Варіант 2: Trivy

```powershell
trivy image digital-dekanat-api:lab9
```

## Реалізовані заходи безпеки

1. Використано мінімальний базовий образ `python:3.12-slim`.
2. Додано `.dockerignore`, щоб не копіювати зайві файли у Docker-образ.
3. Створено окремого користувача `appuser`.
4. Контейнер запускається без прав root.
5. Застосунок запускається на порту 5000.
6. Показано команду запуску з обмеженням оперативної памʼяті та CPU.
7. Додано команди для аналізу вразливостей образу.

## Тестові маршрути API

- `GET /` — інформація про лабораторну роботу;
- `GET /health` — перевірка стану сервісу;
- `GET /students` — приклад даних цифрового деканату.
