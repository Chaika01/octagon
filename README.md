# octagon

API для управления книгами и категориями. Реализовано на **FastAPI** с использованием **PostgreSQL** и **SQLAlchemy**.

### 1  Клонируйте репозиторий
```bash
git clone https://github.com/Chaika01/octagon
cd octagon
```

### 2  Создайте и активируйте виртуальное окружение
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3  Установите зависимости
```bash
pip install -r requirements.txt
```

### 4  Настройте переменные окружения
Создайте файл `.env` в корне проекта и укажите параметры подключения к базе данных:
```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=octagon_db
DB_USER=octagon
DB_PASSWORD=12345
```

### 5  Запустите PostgreSQL
```bash
sudo service postgresql start
```

### 6. Инициализируйте базу данных
```bash
python -m app.init_db
```
*Эта команда создаст таблицы и наполнит их начальными данными.*

### 7. Запустите сервер
```bash
uvicorn app.main:app --reload
```

### 8. Откройте документацию в браузере
- Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
