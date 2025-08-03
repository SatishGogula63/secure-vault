# SecureVault 🔐

A Django-based web application that lets authenticated users securely store, encrypt, decrypt, and manage multiple private keys – all protected by user-supplied passphrases.

---

## ✨ Features

- User authentication (login/logout)
- Store multiple private keys (as text)
- Per-key encryption using user-entered passphrase (not stored anywhere)
- Decrypt on demand by re-entering passphrase
- Delete keys anytime
- Bootstrap-styled interface

---

## 🛠️ Tech Stack

- Django 4.2 LTS
- Python 3.x
- SQLite (default Django DB)
- Bootstrap 5
- `cryptography` library for encryption
- `django-crispy-forms` for cleaner Bootstrap forms

---

## 🚀 Setup Instructions

1. **Clone this repository**
   ```bash
   git clone <repo-url>
   cd securevault

2. **Install packages**
    ```bash
   pip install django==4.2 cryptography django-crispy-forms crispy-bootstrap5

3. **Apply Migration**
   ```bash
    python manage.py makemigrations
    python manage.py migrate

4. **Create superuser**
    ```bash
   python manage.py createsuperuser

5. **Run the server**
   ```bash
   python manage.py runserver
   
Now visit: http://127.0.0.1:8000 in your browser.
