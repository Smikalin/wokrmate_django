# PostgreSQL Setup Guide

## 🐘 **Настройка PostgreSQL для проекта**

### **Вариант 1: Использование Docker (Рекомендуется)**

1. **Запустите PostgreSQL через Docker Compose:**
   ```bash
   # Запуск только базы данных
   docker-compose up db -d
   
   # Или запуск всего приложения
   docker-compose up --build
   ```

2. **Выполните миграции:**
   ```bash
   docker-compose exec web python manage.py migrate
   ```

3. **Создайте суперпользователя:**
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

### **Вариант 2: Локальная установка PostgreSQL**

1. **Скачайте и установите PostgreSQL:**
   - Windows: https://www.postgresql.org/download/windows/
   - macOS: `brew install postgresql`
   - Ubuntu: `sudo apt-get install postgresql postgresql-contrib`

2. **Запустите PostgreSQL:**
   ```bash
   # Windows (если установлен как служба)
   net start postgresql
   
   # macOS
   brew services start postgresql
   
   # Ubuntu
   sudo systemctl start postgresql
   ```

3. **Создайте базу данных:**
   ```bash
   # Подключитесь к PostgreSQL
   psql -U postgres
   
   # Создайте базу данных
   CREATE DATABASE workmate_videos;
   
   # Выйдите
   \q
   ```

### **Вариант 3: Использование Docker напрямую**

1. **Запустите PostgreSQL в Docker:**
   ```bash
   docker run --name postgres-videos \
     -e POSTGRES_DB=workmate_videos \
     -e POSTGRES_USER=postgres \
     -e POSTGRES_PASSWORD=postgres \
     -p 5432:5432 \
     -d postgres:15
   ```

### **Настройка проекта**

#### **Для Docker Compose (автоматически):**
- Настройки уже включены в `docker-compose.yml`
- База данных доступна по адресу `db:5432` внутри контейнеров
- Локально доступна по адресу `localhost:5432`

#### **Для локальной разработки:**
Обновите `config/settings.py`:
```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "workmate_videos",
        "USER": "postgres",
        "PASSWORD": "postgres",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

#### **Использование переменных окружения:**
Создайте файл `.env`:
```bash
DB_ENGINE=django.db.backends.postgresql
DB_NAME=workmate_videos
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

### **Проверка подключения**

```bash
# Для Docker Compose
docker-compose exec web python manage.py dbshell

# Для локальной установки
python manage.py dbshell

# Или проверьте через psql
psql -U postgres -d workmate_videos
```

### **Устранение проблем**

1. **Ошибка подключения:**
   - Проверьте, что PostgreSQL запущен
   - Проверьте порт (по умолчанию 5432)
   - Проверьте имя пользователя и пароль

2. **Ошибка базы данных не существует:**
   ```sql
   CREATE DATABASE workmate_videos;
   ```

3. **Ошибка прав доступа:**
   ```sql
   GRANT ALL PRIVILEGES ON DATABASE workmate_videos TO postgres;
   ```

4. **Порт уже занят:**
   - Измените порт в настройках
   - Или остановите другие экземпляры PostgreSQL

### **Команды для работы с проектом**

```bash
# Запуск в Docker
docker-compose up --build

# Миграции
docker-compose exec web python manage.py migrate

# Создание суперпользователя
docker-compose exec web python manage.py createsuperuser

# Генерация тестовых данных
docker-compose exec web python manage.py generate_test_data

# Демонстрация ORM запросов
docker-compose exec web python manage.py demo_orm_queries
```

### **Доступ к приложению**

- **Админка:** http://localhost:8000/admin/
- **API:** http://localhost:8000/api/v1/
- **База данных:** localhost:5432 (workmate_videos)

### **Остановка**

```bash
# Остановка Docker Compose
docker-compose down

# Остановка только базы данных
docker-compose stop db
```
