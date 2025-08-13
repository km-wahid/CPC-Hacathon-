# CPC-Hacathon-  

> A hackathon project for automating club tasks and WhatsApp messaging for DIU Computer Programming Club.

---

## Table of Contents
- [About the Project](#about-the-project)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

---

## About the Project
CPC-Hacathon- was developed to streamline club management and automate repetitive tasks. Users can log in, manage tasks, upload CSV files, and send WhatsApp messages automatically using Selenium and unique Chrome profiles.  

**Goal:** Improve efficiency and reduce manual work for the DIU Computer Programming Club.

---

## Features
- ✅ User authentication (login, registration)  
- ✅ Admin panel to manage users and roles  
- ✅ CSV upload and parsing  
- ✅ WhatsApp automation with Selenium  
- ✅ Campaign management and message sending  
- ✅ Real-time QR code feedback (Node.js + WebSocket)  
- ✅ Multiple Chrome profile management per user  

---

## Tech Stack
- **Backend:** Django, Python  
- **Frontend:** HTML, CSS, Tailwind CSS, JavaScript  
- **Automation:** Selenium WebDriver  
- **Messaging:** WhatsApp Web automation  
- **Real-Time Features:** Django Channels, WebSocket  
- **Database:** SQLite/PostgreSQL  
- **Version Control:** Git, GitHub  

---

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/km-wahid/CPC-Hacathon-.git
cd CPC-Hacathon-
###2
python -m venv env
source env/bin/activate      # Mac/Linux
env\Scripts\activate         # Windows
###4
pip install -r requirements.txt


###3
python manage.py migrate

###4
python manage.py migrate


###5

python manage.py createsuperuser


###6

python manage.py runserver






