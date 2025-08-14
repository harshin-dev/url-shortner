<<<<<<< HEAD
# url-shortner
=======
# URL Shortener

A simple URL shortener built with Django backend and Bootstrap frontend.

## Features

- ✅ Accepts long URLs and generates shortened links
- ✅ Custom short codes - choose your own link name
- ✅ Redirects shortened links to original URLs  
- ✅ QR code generation with download option
- ✅ URL management - view, copy, and delete shortened URLs
- ✅ Stores URL mappings in SQLite database
- ✅ Clean Bootstrap UI with copy functionality
- ✅ Docker setup for one-command deployment

## Quick Start

### Option 1: Docker (Recommended)
```bash
# If you have docker-compose:
docker-compose up --build

# If you have Docker Desktop (newer versions):
docker compose up --build

# Or use the start script:
./start.sh
```

### Option 2: Local Development
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Usage

1. Open http://127.0.0.1:8080 in your browser
2. Enter a long URL in the input field
3. Optionally enter a custom short code (3-50 characters, letters/numbers/hyphens/underscores)
4. Click "Shorten URL" to generate a short URL
5. Click "Generate QR Code" to create a scannable QR code
6. Click "Download QR" to save the QR code as PNG
7. Copy and share the shortened link or QR code
8. The shortened link will redirect to the original URL

### Custom Short Codes
- Leave the custom code field empty for random 6-character codes
- Use your own memorable codes like `my-link` or `project2024`
- Codes must be unique and URL-safe (letters, numbers, hyphens, underscores)
- Reserved words like `admin`, `api`, `shorten` are not allowed

## API Endpoints

- `GET /` - Web interface
- `GET /manage/` - URL management interface
- `POST /shorten/` - Create shortened URL
- `DELETE /delete/<short_code>/` - Delete shortened URL
- `GET /qr/<short_code>/` - Generate and download QR code
- `GET /<short_code>/` - Redirect to original URL

## Tech Stack

- **Backend**: Django 4.2.7
- **Frontend**: HTML, CSS, Bootstrap 5.1.3
- **Database**: SQLite (in-memory storage)
- **Deployment**: Docker & Docker Compose
>>>>>>> master
