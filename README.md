# 🌲 Forest & Wildlife Management System (FWMS)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.x-092E20.svg?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3.svg?logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![Leaflet](https://img.shields.io/badge/Leaflet-GIS%20Mapping-199900.svg?logo=leaflet&logoColor=white)](https://leafletjs.com/)
[![Chart.js](https://img.shields.io/badge/Chart.js-Analytics-FF6384.svg?logo=chartdotjs&logoColor=white)](https://www.chartjs.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A web-based database management and analytics platform built with **Django** for monitoring and managing wildlife populations, forest conservation zones, ranger deployments, and conservation activities.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [System Architecture & Data Models](#-system-architecture--data-models)
- [Project Directory Structure](#-project-directory-structure)
- [Prerequisites](#-prerequisites)
- [Step-by-Step Installation & Setup](#-step-by-step-installation--setup)
- [Application Routing & URL Endpoints](#-application-routing--url-endpoints)
- [CSV Bulk Import Format](#-csv-bulk-import-format)
- [Troubleshooting & FAQs](#-troubleshooting--faqs)
- [License](#-license)

---

## 🌿 Overview

The **Forest & Wildlife Management System (FWMS)** is a centralized information system designed for conservationists, forest officers, and wildlife researchers. It streamlines data collection, spatial zone mapping, ranger patrol tracking, and real-time species analytics.

---

## ✨ Key Features

### 🐾 1. Wildlife & Animal Tracking
- **Full CRUD Management**: Add, view, edit, and delete animal records.
- **Dynamic Search & Filtering**: Multi-field search by animal name, species, forest zone, or IUCN conservation status.
- **Detailed Profiles**: Detailed views for individual species and their assigned habitats.

### 🗺️ 2. Interactive GIS Zone Mapping
- **OpenStreetMap & Leaflet.js**: Spatial visualization of all forest conservation zones with custom geo-markers.
- **Quick-Zoom Selector**: Interactive dropdown to quickly locate and center onto specific forest zones with popup metadata.

### 📊 3. Analytics & Reporting Dashboard
- **Zone-wise Population Metrics**: Bar chart comparing total animal counts and distinct species across forest zones.
- **Species Breakdown**: Pie chart displaying distribution of species across recorded populations.
- **Powered by Chart.js**: Fully responsive, dynamic client-side rendering.

### 📄 4. Data Import & Export
- **Bulk CSV Ingestion**: Upload CSV files (e.g., `animals.csv`) to automatically create animals, zones, and conservation statuses in bulk.
- **CSV Data Export**: Download raw animal data in CSV format for external analysis.
- **PDF Report Generation**: Generate and download formatted PDF reports on-demand using **ReportLab**.

### 🛡️ 5. Ranger Patrol Management
- Track registered wildlife rangers, ranger IDs, contact numbers, and their assigned patrol zones.

### 🌱 6. Conservation Activities
- Log and monitor specialized conservation initiatives linked with specific IUCN status levels.

### 🔐 7. Role-Based Access & Authentication
- User login/logout with session management.
- Access-control mixins (`AdminRequiredMixin`, `LoginRequiredMixin`) protecting critical write/delete operations for authorized staff only.

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Backend Framework** | [Django 5.x](https://www.djangoproject.com/) (Python) |
| **Database** | SQLite3 (Default, easily configurable to PostgreSQL/MySQL) |
| **Frontend UI** | HTML5, Django Template Language (DTL), [Bootstrap 5.3](https://getbootstrap.com/) |
| **GIS / Mapping** | [Leaflet.js](https://leafletjs.com/) with OpenStreetMap |
| **Charts & Analytics** | [Chart.js](https://www.chartjs.org/) |
| **Document Generation** | [ReportLab](https://www.reportlab.com/) (PDF engine) |

---

## 📐 System Architecture & Data Models

The system is structured around 5 core relational models:

```mermaid
erDiagram
    ForestZone ||--o{ Animal : "contains"
    ForestZone ||--o{ Ranger : "assigned to"
    ConservationStatus ||--o{ Animal : "categorizes"
    ConservationStatus ||--o{ ConservationActivity : "targets"

    ForestZone {
        int id PK
        string name
        float latitude
        float longitude
    }

    ConservationStatus {
        int id PK
        string name
    }

    Animal {
        int id PK
        string name
        string species
        int zone_id FK
        int conservation_status_id FK
    }

    Ranger {
        int id PK
        string name
        string ranger_id
        string phone
        int zone_id FK
    }

    ConservationActivity {
        int id PK
        string activity_name
        text description
        int conservation_status_id FK
    }
```

---

## 📁 Project Directory Structure

```text
DB project/
├── README.md                              # Main Project Documentation
├── venv/                                  # Python Virtual Environment
└── forest_wildlife_mgmt/                  # Main Project Directory
    ├── manage.py                          # Django Management CLI tool
    ├── animals.csv                        # Sample CSV dataset for bulk upload
    ├── requirements.txt                   # Python dependencies list
    ├── db.sqlite3                         # SQLite Database file
    ├── forest_wildlife_mgmt/              # Django Project Root Settings
    │   ├── __init__.py
    │   ├── settings.py                    # Project Configuration & Installed Apps
    │   ├── urls.py                        # Root URL routing configuration
    │   ├── asgi.py                        # ASGI server entry point
    │   └── wsgi.py                        # WSGI server entry point
    └── forest_app/                        # Primary Django Application
        ├── admin.py                       # Django Admin models registration
        ├── apps.py                        # Application configuration
        ├── forms.py                       # Django Form classes (Zone, Animal, Ranger, CSV)
        ├── models.py                      # ORM Database Models (Zone, Animal, Status, etc.)
        ├── urls.py                        # Application URL routes
        ├── views.py                       # Business logic & view functions / Class-Based Views
        ├── migrations/                    # Database migration history
        │   └── 0001_initial.py
        └── templates/                     # Application HTML Templates
            ├── base.html                  # Shared layout & navigation header
            ├── login.html                 # User authentication page
            ├── main_home.html             # Hub dashboard navigation
            ├── home.html                  # Forest zones list
            ├── add_forest_zone.html       # Create new zone form
            ├── edit_forest_zone.html      # Update zone form
            ├── zone_map.html              # Leaflet GIS interactive map
            ├── animal_list.html           # Animal search & table list
            ├── animal_form.html           # Create/Edit animal form
            ├── animal_detail.html         # Individual animal details
            ├── animal_confirm_delete.html # Animal deletion confirmation
            ├── import_animals.html        # CSV file upload interface
            ├── dashboard.html             # Chart.js analytics graphs
            ├── ranger_list.html           # Ranger directory
            ├── ranger_form.html           # Add/Edit ranger form
            ├── ranger_confirm_delete.html # Ranger deletion confirmation
            ├── conservation_activity_list.html
            ├── conservation_activity_form.html
            └── conservation_activity_confirm_delete.html
```

---

## ⚙️ Prerequisites

Ensure you have the following installed on your machine:
- **Python 3.10+** (Python 3.11, 3.12, or 3.13 recommended) — [Download Python](https://www.python.org/downloads/)
- **Git** (optional, for version control)

Check your Python version:
```bash
python --version
```

---

## 🚀 Step-by-Step Installation & Setup

### 1. Open Terminal / Command Prompt
Navigate to the project root directory:
```bash
# Windows PowerShell / CMD
cd "d:\tpec mod 5\New folder\DB project\forest_wildlife_mgmt"

# Linux / macOS
cd "path/to/DB project/forest_wildlife_mgmt"
```

---

### 2. Set Up a Virtual Environment *(Recommended)*

Create a virtual environment (if not already created):
```bash
python -m venv venv
```

Activate the virtual environment:
- **Windows (PowerShell):**
  ```powershell
  ..\venv\Scripts\Activate.ps1
  # or if venv is inside the current folder:
  .\venv\Scripts\activate
  ```
- **Windows (Command Prompt):**
  ```cmd
  ..\venv\Scripts\activate.bat
  ```
- **macOS / Linux:**
  ```bash
  source ../venv/bin/activate
  ```

---

### 3. Install Required Dependencies

Install dependencies from `requirements.txt`:
```bash
pip install -r requirements.txt
```

*(Alternatively, install the required packages directly)*:
```bash
pip install Django reportlab
```

---

### 4. Apply Database Migrations

Run database migrations to initialize tables:
```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 5. Create an Administrator Account (Superuser)

To access staff-only features (adding/editing animals, Django admin panel), create a superuser:
```bash
python manage.py createsuperuser
```
Follow the prompts to enter a **username**, **email**, and **password**.

---

### 6. Start the Development Server

Run Django's built-in server:
```bash
python manage.py runserver
```

Once started, open your web browser and navigate to:
👉 **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

### 7. Populate Data via Bulk CSV Import (Optional)

1. Log in with your superuser account at **`http://127.0.0.1:8000/login/`**.
2. Navigate to **Import CSV** (`http://127.0.0.1:8000/animals/import/`).
3. Select the provided `animals.csv` file located in the `forest_wildlife_mgmt/` directory.
4. Click **Upload** to populate forest zones, conservation statuses, and animal records automatically.

---

## 🌐 Application Routing & URL Endpoints

| URL Route | View / Handler | Access Level | Description |
| :--- | :--- | :--- | :--- |
| `/` | `main_home` | Logged In | Main navigation hub and system dashboard |
| `/login/` | `user_login` | Public | User authentication login page |
| `/logout/` | `LogoutView` | Logged In | Log out current user |
| `/admin/` | `admin.site.urls` | Staff/Superuser | Django built-in Administration panel |
| `/dashboard/` | `dashboard` | Public | Visual charts & statistical analytics |
| `/zones/` | `home` | Public | List of all registered forest zones |
| `/zones/add/` | `add_forest_zone` | Logged In | Create a new forest zone record |
| `/zones/edit/<id>/` | `edit_forest_zone` | Logged In | Update existing forest zone |
| `/zones/map/` | `zone_map` | Public | Leaflet.js interactive geospatial map |
| `/animals/` | `animal_list` | Public | Animals list with multi-field search bar |
| `/animals/<id>/` | `AnimalDetailView` | Public | Detailed view of a specific animal |
| `/animals/add/` | `AnimalCreateView` | Staff/Admin | Form to create a new animal entry |
| `/animals/<id>/edit/` | `AnimalUpdateView` | Staff/Admin | Form to update animal entry |
| `/animals/<id>/delete/`| `AnimalDeleteView` | Staff/Admin | Confirmation page to delete animal |
| `/animals/import/` | `import_animals` | Logged In | Bulk upload dataset from CSV file |
| `/export/csv/` | `export_animals_csv`| Public | Download animals data as CSV file |
| `/export/pdf/` | `export_animals_pdf`| Public | Download animals report as PDF |
| `/rangers/` | `ranger_list` | Public | List of all wildlife rangers |
| `/rangers/add/` | `ranger_add` | Logged In | Register a new ranger |
| `/rangers/<id>/edit/` | `ranger_edit` | Logged In | Edit ranger information |
| `/rangers/<id>/delete/`| `ranger_delete` | Logged In | Delete ranger record |
| `/conservation/` | `conservation_activity_list` | Public | List conservation initiatives |
| `/conservation/add/` | `conservation_activity_add` | Logged In | Add new conservation activity |
| `/conservation/<id>/edit/` | `conservation_activity_edit` | Logged In | Edit conservation activity |
| `/conservation/<id>/delete/` | `conservation_activity_delete` | Logged In | Delete conservation activity |

---

## 📑 CSV Bulk Import Format

When importing animals via `/animals/import/`, ensure your CSV file adheres to the following header format:

```csv
name,species,conservation_status,zone,latitude,longitude
Bengal Tiger,Panthera tigris tigris,Endangered,Sundarbans Zone,21.9497,89.1833
Asiatic Lion,Panthera leo persica,Endangered,Gir Forest Zone,21.1387,70.8239
Snow Leopard,Panthera uncia,Vulnerable,Himalayas Conservation Zone,34.5553,77.5497
```

- **`name`**: Common name of the animal
- **`species`**: Scientific or taxonomic name
- **`conservation_status`**: IUCN conservation category (*e.g., Endangered, Vulnerable, Critically Endangered, Least Concern*)
- **`zone`**: Name of the forest or wildlife zone
- **`latitude`** & **`longitude`**: Geographic coordinates of the zone (used for map plotting)

---

## 🔧 Troubleshooting & FAQs

### 1. `ModuleNotFoundError: No module named 'reportlab'`
- **Fix:** Install `reportlab` inside your active virtual environment:
  ```bash
  pip install reportlab
  ```

### 2. `Port 8000 is already in use`
- **Fix:** Run the development server on a different port:
  ```bash
  python manage.py runserver 8080
  ```

### 3. `Permission Denied` when adding/editing animals
- **Fix:** Adding and updating animals requires staff permissions (`AdminRequiredMixin`). Ensure you are logged in with an account that has `is_staff=True` (e.g., your superuser account created via `createsuperuser`).

### 4. Database reset / clean state
- **Fix:** Delete `db.sqlite3` in `forest_wildlife_mgmt/` and re-run migrations:
  ```bash
  python manage.py migrate
  python manage.py createsuperuser
  ```

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).
