# 🏥 MedBot – AI Powered Hospital Assistant

An AI-powered healthcare assistant that helps patients interact with hospital services through an intelligent chatbot. MedBot provides appointment booking, doctor information, hospital details, emergency guidance, and secure cloud-based appointment management using IBM Watson Assistant and IBM Cloudant.

---

# 📌 Project Overview

MedBot is a web-based AI-powered Hospital Assistant developed to simplify patient interaction with healthcare services. The application uses IBM Watson Assistant for intelligent conversations, Flask for backend API development, IBM Cloudant for secure cloud database storage, and Docker for containerized deployment.

The system reduces manual hospital inquiries and improves healthcare accessibility by providing instant responses and online appointment booking.

---

# ❗ Problem Statement

Many hospitals still rely on manual appointment booking and patient inquiry systems. Patients often experience:

- Long waiting time for appointments
- Manual inquiry process
- Difficulty finding the correct doctor
- Limited healthcare support outside working hours
- Poor appointment management
- Increased workload on reception staff

---

# 💡 Proposed Solution

MedBot provides an AI-powered virtual hospital assistant that allows users to:

- Book appointments online
- Get doctor information
- View hospital details
- Receive emergency guidance
- Interact with an AI chatbot
- Store appointment data securely in IBM Cloudant

---

# ✨ Features

- 🤖 IBM Watson AI Chatbot
- 📅 Online Appointment Booking
- 👨‍⚕️ Doctor Information
- 🏥 Hospital Information
- 🚨 Emergency Assistance
- ☁ IBM Cloudant Database
- 🌐 Responsive Web Interface
- 🐍 Flask REST APIs
- 🐳 Docker Containerization

---

# 🛠 Technology Stack

## Frontend

- HTML5
- CSS3
- JavaScript

## Backend

- Python
- Flask

## Artificial Intelligence

- IBM Watson Assistant

## Database

- IBM Cloudant (NoSQL)

## Deployment

- Docker
- Docker Compose

## Development Tools

- Visual Studio Code
- Postman
- Git
- GitHub

---

# ☁ IBM Cloud Services Used

- IBM Watson Assistant
- IBM Cloudant NoSQL Database

---

# 🏗 System Architecture

```
                User
                  │
                  ▼
      HTML • CSS • JavaScript
                  │
                  ▼
      IBM Watson Assistant
                  │
                  ▼
          Flask REST API
                  │
                  ▼
      IBM Cloudant Database
```

---

# 📂 Project Structure

```
medbot-project/

│

├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── backend/
│   ├── app.py
│   ├── cloudant_db.py
│   ├── config.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .dockerignore
│   └── .env
│
├── docker-compose.yml
│
├── README.md
│
└── screenshots/
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/medbot.git

cd medbot-project
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

Activate Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
cd backend

pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file inside the **backend** folder.

```env
FLASK_PORT=5000

CLOUDANT_URL=YOUR_CLOUDANT_URL

CLOUDANT_APIKEY=YOUR_API_KEY

CLOUDANT_DB=medbot
```

---

## Run Backend

```bash
cd backend

python app.py
```

Backend URL

```
http://localhost:5000
```

---

## Run Frontend

Open

```
frontend/index.html
```

or use

```bash
python -m http.server 5500
```

Frontend URL

```
http://localhost:5500
```

---

# 🐳 Docker Setup

## Build Docker Image

```bash
docker compose build
```

## Run Docker Container

```bash
docker compose up
```

Backend will be available at:

```
http://localhost:5000
```

---

# 📡 API Endpoints

## Home

```
GET /
```

---

## Health Check

```
GET /health
```

---

## Book Appointment

```
POST /appointment
```

---

## View Appointments

```
GET /appointments
```

---

## Doctor Information

```
GET /doctors
```

---

## Hospital Information

```
GET /hospital-location
```

---

# 📷 Screenshots

Add screenshots here:

- Home Page
- IBM Watson Assistant
- Appointment Booking
- IBM Cloudant Database
- Docker Running
- API Testing

---

# 🌍 Real Life Applications

- Hospitals
- Clinics
- Healthcare Centers
- Diagnostic Laboratories
- Medical Colleges
- Telemedicine Platforms

---

# 📈 Future Scope

- Voice Assistant
- Live Nearby Hospital Finder
- GPS Integration
- Online Payment
- Email & SMS Notifications
- Admin Dashboard
- Patient Login System
- Video Consultation
- AI Symptom Prediction
- Mobile Application

---

# ⚠ Current Limitations

- No user authentication
- Static doctor information
- No payment gateway
- No GPS support
- No video consultation
- Chat history is not stored

---

# 📚 Learning Outcomes

During this project the following concepts were learned:

- Artificial Intelligence
- IBM Watson Assistant
- IBM Cloudant
- REST API Development
- Flask Framework
- Docker
- HTML
- CSS
- JavaScript
- Cloud Computing
- API Integration
- Full Stack Development

---



---



# ⭐ Acknowledgements

- IBM Watson Assistant
- IBM Cloudant
- Flask Documentation
- Docker Documentation
- Open Source Community