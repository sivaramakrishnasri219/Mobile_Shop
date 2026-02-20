# # 📱 Mobile_Shop – Django E-Commerce Project

Mobile_Shop is a full-stack Django-based e-commerce web application for selling mobile phones online.  
It includes product management, filtering, cart system, and admin dashboard features.

---

## 🚀 Features

- 🛍 Product listing page
- 🔎 Product search & filtering
- 📄 Product detail page
- 🛒 Add to cart functionality
- 💳 Checkout system (basic)
- 🔐 User authentication (Login / Register)
- 🛠 Admin dashboard for product management
- 📊 REST API support (Django REST Framework)

---

## 🏗 Tech Stack

- **Backend:** Python, Django
- **API:** Django REST Framework
- **Frontend:** HTML, CSS, Bootstrap, JavaScript
- **Database:** SQLite (Development)
- **Version Control:** Git

---

## 📂 Project Structure
Mobile_Shop/
│
├── mobile_shop/ # Main Django project
├── products/ # Products app
├── users/ # Authentication app
├── templates/ # HTML templates
├── static/ # CSS, JS, Images
├── manage.py
├── requirements.txt
└── README.md


---

## ⚙️ Installation Guide
git clone https://github.com/your-username/Mobile_Shop.git

### 1️⃣ Clone the Repository
cd Mobile_Shop

### 2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate # Windows


### 3️⃣ Install Dependencies
pip install -r requirements.txt

### 4️⃣ Run Migrations
python manage.py migrate

### 5️⃣ Create Superuser
python manage.py createsuperuser

### 6️⃣ Run Server
python manage.py runserver

### Open in browser:
http://127.0.0.1:8000/


---

## 🔑 Admin Panel
Access admin dashboard:
http://127.0.0.1:8000/admin/


Use superuser credentials created earlier.

---

## 🧪 API Endpoints (Example)
GET /api/products/
POST /api/products/
GET /api/products/<id>/

<img width="960" height="478" alt="image" src="https://github.com/user-attachments/assets/07b7944e-d979-49f1-8876-0c4f7da5133d" />

## 🌐 Future Improvements
- Online payment integration
- Order tracking system
- Product reviews & ratings
- Deployment on cloud (AWS / Render / Railway)
- React frontend integration

---

## 👨‍💻 Author

**Sivaramakrishna Ch**  
Python & Django Developer  


