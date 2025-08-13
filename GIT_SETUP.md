# Git Setup Guide

## 🚀 **Настройка Git и пуша в удаленный репозиторий**

### **1. Локальный репозиторий уже создан**

Проект уже инициализирован как Git репозиторий и содержит первый коммит.

### **2. Создание удаленного репозитория**

#### **GitHub:**
1. Перейдите на https://github.com/
2. Нажмите "New repository"
3. Введите имя репозитория (например, `workmate-django`)
4. Выберите "Public" или "Private"
5. **НЕ** инициализируйте с README, .gitignore или license
6. Нажмите "Create repository"

#### **GitLab:**
1. Перейдите на https://gitlab.com/
2. Нажмите "New project"
3. Введите имя проекта
4. Выберите видимость
5. Нажмите "Create project"

### **3. Подключение к удаленному репозиторию**

После создания репозитория, выполните команды:

```bash
# Добавьте удаленный репозиторий
git remote add origin https://github.com/YOUR_USERNAME/workmate-django.git

# Или для GitLab
git remote add origin https://gitlab.com/YOUR_USERNAME/workmate-django.git

# Проверьте подключение
git remote -v
```

### **4. Пуш в удаленный репозиторий**

```bash
# Первый пуш (установка upstream)
git push -u origin master

# Последующие пуши
git push
```

### **5. Альтернативные команды**

#### **Если используете SSH:**
```bash
git remote add origin git@github.com:YOUR_USERNAME/workmate-django.git
git push -u origin master
```

#### **Если используете main ветку:**
```bash
git branch -M main
git push -u origin main
```

### **6. Проверка статуса**

```bash
# Проверьте статус
git status

# Проверьте историю коммитов
git log --oneline

# Проверьте удаленные репозитории
git remote -v
```

### **7. Дополнительные команды**

#### **Создание новой ветки:**
```bash
git checkout -b feature/new-feature
git push -u origin feature/new-feature
```

#### **Обновление локального репозитория:**
```bash
git pull origin master
```

#### **Просмотр изменений:**
```bash
git diff
git log --oneline -10
```

### **8. Структура проекта в Git**

```
workmate_django/
├── config/                 # Django конфигурация
├── users/                  # Приложение пользователей
├── videos/                 # Приложение видео
├── media/                  # Медиа файлы (в .gitignore)
├── venv/                   # Виртуальное окружение (в .gitignore)
├── manage.py              # Django управление
├── requirements.txt       # Зависимости
├── docker-compose.yml     # Docker конфигурация
├── Dockerfile             # Docker образ
├── README.md              # Документация
├── POSTGRESQL_SETUP.md    # Инструкции по PostgreSQL
├── .gitignore            # Git игнорирование
└── GIT_SETUP.md          # Этот файл
```

### **9. Важные файлы**

- **`.gitignore`** - исключает ненужные файлы
- **`README.md`** - основная документация
- **`POSTGRESQL_SETUP.md`** - инструкции по настройке БД
- **`requirements.txt`** - зависимости Python
- **`docker-compose.yml`** - конфигурация Docker

### **10. Безопасность**

⚠️ **Важно:** Не коммитьте секретные данные:
- Пароли
- API ключи
- Файлы `.env` с секретами
- Приватные ключи

Все секретные данные должны быть в `.gitignore` или в переменных окружения.
