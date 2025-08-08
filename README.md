# 🛠️ Resource Booking System (Django + PostgreSQL)

A backend system to manage bookings for limited-quantity resources (e.g., tickets, vehicles, items) using Django and Django REST Framework.

---

## 🚀 Features

- 🔐 Token-based login (`getTokenForLogin`)
- 📦 View available resources (`getAllResources`)
- 📥 Book a resource (`bookResource`)
- 📄 View your bookings (`getBookings`)

---

## ⚙️ Tech Stack

- Python 3.11+
- Django 4.x
- Django REST Framework
- PostgreSQL
- python-dotenv

---

## 🧑‍💻 Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/resource_booking_system.git
cd resource_booking_system
```

Or download and unzip the project manually.

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# OR
source venv/bin/activate  # On macOS/Linux
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is missing, use:

```bash
pip install django djangorestframework psycopg2-binary python-dotenv djangorestframework-authtoken
```

---

### 4️⃣ Set Up PostgreSQL Locally

Open pgAdmin or terminal and run:

```sql
CREATE DATABASE resource_booking;
CREATE USER booking_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE resource_booking TO booking_user;
```

---

### 5️⃣ Add Environment Variables

Create a `.env` file in the root folder:

```env
DB_NAME=resource_booking
DB_USER=booking_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
SECRET_KEY=your_django_secret_key
DEBUG=True
```

To generate `SECRET_KEY`, run:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

---

### 6️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 7️⃣ Create a Superuser

```bash
python manage.py createsuperuser
```

---

### 8️⃣ Start the Server

```bash
python manage.py runserver
```

Now visit: http://127.0.0.1:8000/

---

## 🔐 Authentication: Get Token

### URL:
```http
POST /api/getTokenForLogin/
```

### Body (form-data or x-www-form-urlencoded):
```
username=your_username
password=your_password
```

### Response:
```json
{
  "token": "your_token_here"
}
```

Use this token in the `Authorization` header:

```
Authorization: Token your_token_here
```

---

## 📡 API Endpoints

### ✅ Get All Resources
```http
GET /api/getAllResources/
```

### ✅ Book a Resource
```http
POST /api/bookResource/
```
**Body:**
```json
{
  "resource": 1,
  "quantity": 2
}
```

### ✅ Get Bookings by User
```http
GET /api/getBookings/
```

---

## 👤 Create a Normal User

```bash
python manage.py shell
```

```python
from django.contrib.auth.models import User
User.objects.create_user(username='user1', password='userpass123')
exit()
```

---

## 🛠️ Admin Panel

Visit: http://127.0.0.1:8000/admin

Login with your superuser to manage users, resources, bookings.

---

## 🧪 Postman Testing Flow

1. Get token → `POST /api/getTokenForLogin/`
2. Add header: `Authorization: Token your_token_here`
3. Test: `/api/getAllResources/`, `/api/bookResource/`, `/api/getBookings/`

---

## ✅ Tests and Coverage

This project includes automated tests to ensure core functionality and edge case handling.

### 🔧 Run Tests

```bash
python manage.py test --verbosity=2
```

### ✅ Included Test Cases

| Test Case                              | Description                                                 |
|----------------------------------------|-------------------------------------------------------------|
| `test_list_resources`                  | Lists all available resources                               |
| `test_valid_booking`                   | Books a valid resource with valid quantity                  |
| `test_booking_exceeding_quantity`      | Fails if booking quantity exceeds availability              |
| `test_booking_zero_quantity`           | Fails if booking with quantity `0`                          |
| `test_booking_negative_quantity`       | Fails if booking with negative quantity                     |
| `test_booking_invalid_resource`        | Fails if booking a non-existing resource ID                 |
| `test_booking_without_authentication`  | Fails if booking attempted without login/token              |

All test cases are included in `booking_app/tests.py`.

---

## 📄 License

This project is built for learning and demo purposes.

---


## 🛠️ Docker Setup & Run Instructions

Follow these steps if you want to run the project using Docker and Docker Compose.

### 🐳 Requirements

- Docker
- Docker Compose

### 📂 Project Structure

Ensure your project contains the following files:

- `Dockerfile`
- `docker-compose.yml`
- `wait-for-it.sh`

### 🐘 PostgreSQL will be automatically configured inside the container.

### ▶️ Steps to Run

1. **Build and Start Containers**

```bash
docker compose up --build
```

 ```bash
 docker compose exec web python manage.py migrate
 docker compose exec web python manage.py createsuperuser
```

2. **Access Admin Panel**

Once up, go to: [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin)

3. **Create Superuser (if needed)**

Open a new terminal and run:

```bash
docker compose exec web python manage.py createsuperuser
```

4. **Run Tests (Optional)**

```bash
docker compose exec web python manage.py test
```

---

> ℹ️ The `wait-for-it.sh` script ensures Django waits until PostgreSQL is fully ready before starting.

## 🙌 Author

Made with ❤️ by **Shrikant Pawar**
