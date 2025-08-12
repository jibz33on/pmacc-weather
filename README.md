# 🌤 PM Accelerator Weather App

A simple **Weather Forecast CRUD application** built with **Python (FastAPI)**, showcasing:
- **API integration** (Open-Meteo API)
- **CRUD operations** with a database
- **Frontend templates** (HTML, HTMX)
- **Data export** in multiple formats

This project was created as part of the **PM Accelerator Software Engineer Bootcamp – AI/ML Application** technical assessment.

---

## 📂 Features
- **Create**: Search for weather forecasts by location and date range
- **Read**: View stored weather data in a clean, responsive UI
- **Update**: Modify stored location or date range
- **Delete**: Remove saved weather records
- **Export**: Download data as JSON, CSV, or Markdown
- **API**: Fully functional REST API tested with Postman

---

## 🛠 Tech Stack
- **Backend**: FastAPI, Python 3.13
- **Frontend**: HTML, CSS, HTMX
- **Database**: SQLite (via SQLAlchemy ORM)
- **API Source**: [Open-Meteo API](https://open-meteo.com/)
- **Testing**: Postman

---

## 📦 Installation

### 1️⃣ Clone the repository

git clone https://github.com/<your-username>/pmacc-weather.git
cd pmacc-weather

### 2️⃣ Create a virtual environment

python3 -m venv .venv
source .venv/bin/activate  # Mac/Linux
.venv\Scripts\activate     # Windows

### 3️⃣ Install dependencies

pip install -r requirements.txt


### 4️⃣ Run the app

uvicorn app.main:app --reload
Visit: http://127.0.0.1:8000/

### 📸 Screenshots
Home Page

Postman CRUD

#### 📬 API Endpoints

| Method | Endpoint             | Description              |
|--------|----------------------|--------------------------|
| **POST**   | `/api/requests/`     | Create a weather record  |
| **GET**    | `/api/requests/`     | List all records         |
| **GET**    | `/api/requests/{id}` | Retrieve a single record |
| **PUT**    | `/api/requests/{id}` | Update a record          |
| **DELETE** | `/api/requests/{id}` | Delete a record          |
| **GET**    | `/export.json`       | Export as JSON           |
| **GET**    | `/export.csv`        | Export as CSV            |
| **GET**    | `/export.md`         | Export as Markdown       |


## 🎯 Assessment Goals

This project demonstrates:

- **Ability to integrate APIs in Python**
- **Building CRUD functionality**
- **Frontend & backend integration**
- **Working with databases**
- **Using Postman for API testing**
- **Clean GitHub repository with README**


## 👤 Author

**Jibin Kunjumon**  
[LinkedIn](https://www.linkedin.com/in/jibin-kunjumon-9bbb3542/) | [GitHub](https://github.com/jibz33on)



