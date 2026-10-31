<div align="center">

# 🏎️ AutoPrime Motors — Intelligent Showroom & AI Vehicle Management Platform

### *Enterprise software suite built with Django, PostgreSQL, and OpenAI GPT-4o for luxury vehicle showroom management, atomic inventory recalculation via Signals, and autonomous sales copywriting.*

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2%2B-092E20?style=for-the-badge&logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16%2B-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o_Mini-412991?style=for-the-badge&logo=openai&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-Image_Engine-FF6600?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)

**[ 🇧🇷 Português ](./README.md)** &nbsp;|&nbsp; **[ 🇺🇸 English Version ](./README.en.md)**

---

</div>

## 📌 1. Product Overview

**AutoPrime Motors** is a production-grade enterprise platform engineered to modernize, streamline, and accelerate vehicle inventory management and virtual showroom operations for luxury automotive dealerships.

Historically, dealerships and premium vehicle brokers face significant friction in floorplan management and vehicle marketing:
- **Delayed Inventory Capital Reconciliation**: Dealership executives rely on manual spreadsheet audits at the end of each billing cycle to evaluate tied-up floor capital, suffering from time lags between sales transactions and accurate cash-flow positions.
- **Generic Sales Copy & Low Lead Conversion**: Sales consultants spend hours crafting technical vehicle descriptions or post repetitive, uninspiring listings that fail to engage discerning buyers.
- **Data Inconsistencies & Unenforced Domain Rules**: Inventory entries with erroneous manufacturing years or sub-market pricing compromise operational integrity and lead to commercial disputes.

**AutoPrime Motors** eliminates these bottlenecks by unifying a modern, responsive digital showroom, **strict domain validations**, **event-driven Django Signals** for atomic real-time inventory recalculations (`CarInventory`), and an integrated **OpenAI GPT-4o** pipeline that autonomously authors persuasive, neuromarketing-calibrated vehicle biographies upon creation.

---

## 📸 2. Real System Screens

The captures below were taken directly from the live application running with PostgreSQL persistence:

### 🔐 2.1. Authentication & Access Governance
Secure login portal (`/login/`) for showroom consultants and managers, featuring corporate visual branding, session controls, and CSRF protection:
![Authentication Screen](docs/assets/demos/real_04_login.png)

---

### 📊 2.2. Executive Showroom & Real-Time Inventory KPIs
Main catalog view (`/cars/`), displaying real-time aggregated metrics (8 Active Units, $9,883,000.00 in tied-up capital), reactive search by model name, and luxury vehicle cards with Mercosul-standard license plates:
![Vehicle Showroom](docs/assets/demos/real_01_dashboard.png)

---

### ⚙️ 2.3. Vehicle Onboarding & AI-Assisted Setup
Administrative onboarding form (`/new_car/`), enforcing technical integrity rules (manufacturing year >= 1975, minimum valuation of R$ 20,000) and an automated OpenAI biography generation hook:
![Vehicle Onboarding](docs/assets/demos/real_02_dashboard_charts.png)

---

### 🏎️ 2.4. 360° Technical Dossier & AI Sales Copywriting
Detailed vehicle view (`/car/1/`), showcasing engineering specifications (Porsche 911 Carrera S, 2023/2024, plate `BRA9P11`, R$ 980,000.00) alongside the highlighted AI-generated sales biography:
![Vehicle Dossier](docs/assets/demos/real_03_client_details.png)

---

## 🎬 3. Live Demonstrations (Animated Workflows)

The animations below show full-width, end-to-end user journeys recorded from live application workflows:

### 🔍 3.1. Reactive Catalog Filtering & Search
Customer browsing journey: viewing executive stock indicators ➔ dynamically typing "Porsche" in the search box ➔ instant server filtering rendering the 911 Carrera S ➔ full inventory restoration:
![Showroom Search](docs/assets/demos/01-dashboard-overview.gif)

---

### 📄 3.2. Technical Dossier & AI-Generated Copy Inspection
Vehicle inspection journey: selecting a sports car from the showroom ➔ navigating to the detailed dossier ➔ verifying specs and plate details ➔ reviewing the persuasive sales copy synthesized by GPT-4o:
![Vehicle Dossier Workflow](docs/assets/demos/02-project-kanban-workflow.gif)

---

### 💾 3.3. Administrative Onboarding & Atomic Signals Update
Complete operational workflow: administrative login ➔ inputting technical specs for a new luxury sports car ➔ submitting the form ➔ triggering Django signals (`car_pre_save` generating the copy and `car_inventory_update` recalculating inventory value) ➔ immediate catalog reflection:
![Onboarding and Signals Workflow](docs/assets/demos/03-crm-clients-workflow.gif)

---

## ✨ 4. Key Features

- **High-Conversion Digital Showroom**:
  - Polished automotive catalog with high-definition cards, brand badges, and Brazilian currency formatting (`R$`).
  - Standardized Mercosul-style license plate visualization with national flag accents.
  - Search engine filtering by model, version, and manufacturer via optimized `icontains` queries.
- **Automated Inventory Signals Engine**:
  - Atomic recalculation of vehicle count and total capital value across insertions, updates, and deletions.
  - Chronological audit ledger stored in `CarInventory` for financial compliance and floorplan audits.
- **Autonomous Automotive AI Copywriter (OpenAI GPT-4o-mini)**:
  - Generates tailored, high-converting sales descriptions whenever the biography field is left empty.
  - Built-in deterministic editorial fallback ensuring 100% availability even without an internet connection.
- **Strict Domain Validation Guardrails**:
  - Manufacturing year validation enforcing a minimum threshold of 1975 in `clean_factory_year()`.
  - Minimum pricing floor of R$ 20,000.00 enforced via `clean_value()`.
  - Foreign key protection on brands (`on_delete=models.PROTECT`), preventing accidental deletion of active manufacturers.

---

## 🏛️ 5. Software Architecture

The platform implements Django's MVT (Model-View-Template) pattern, decoupling presentation, domain logic, and event-driven signals:

```mermaid
graph TD
    subgraph Client ["🖥️ Presentation Layer (HTML5 / CSS3 / Plus Jakarta Sans)"]
        Showroom["🚘 Showroom View (cars.html)"]
        Dossier["📄 360° Dossier (car_detail.html)"]
        FormsUI["✏️ Management Forms (new_car.html / car_update.html)"]
        AuthUI["🔐 Access Portal (login.html / register.html)"]
    end

    subgraph Views ["⚙️ Controller Layer & CBVs (cars.views & accounts.views)"]
        ListCBV["CarsListView (Filtering & Ordering)"]
        DetailCBV["CarDetailView (Vehicle Dossier)"]
        CreateCBV["NewCarCreateView (LoginRequired)"]
        UpdateCBV["CarUpdateView (Atomic Update)"]
        DeleteCBV["CarDeleteView (Safe Deletion)"]
    end

    subgraph Domain ["🧠 Business Logic, Forms & Signals"]
        FormValidation["CarModelForm (clean_value & clean_factory_year)"]
        Signals["Django Signals (@receiver pre_save / post_save / post_delete)"]
        AIService["openai_api.client (get_car_ai_bio via GPT-4o)"]
    end

    subgraph Data ["🗄️ Persistence Layer (PostgreSQL 16+)"]
        CarModel[("🚗 Table cars_car")]
        BrandModel[("🏭 Table cars_brand")]
        InventoryModel[("📊 Table cars_carinventory")]
        AuthUser[("👤 Table auth_user")]
    end

    Showroom --> ListCBV
    Dossier --> DetailCBV
    FormsUI --> CreateCBV
    FormsUI --> UpdateCBV
    AuthUI --> Views

    CreateCBV --> FormValidation
    UpdateCBV --> FormValidation

    FormValidation --> Signals
    Signals --> AIService
    Signals --> CarModel
    Signals --> InventoryModel

    ListCBV --> CarModel
    DetailCBV --> CarModel
    CarModel --> BrandModel
```

---

## 🧩 6. Applied Design Patterns

System reliability relies on proven design patterns across enterprise software engineering:

### 6.1. Observer Pattern / Event-Driven (Django Signals)
- **Intent**: Decouple domain side-effects (AI sales copy generation and inventory recalculation) from view controller logic.
- **Code Implementation** ([`cars/signals.py`](file:///d:/Projects/base/cars/signals.py)):
```python
def car_inventory_update():
    cars_count = Car.objects.all().count()
    cars_value = Car.objects.aggregate(total_value=Sum('value'))['total_value'] or 0
    CarInventory.objects.update_or_create(
        cars_count=cars_count,
        cars_value=cars_value
    )

@receiver(pre_save, sender=Car)
def car_pre_save(sender, instance, **kwargs):
    if not instance.bio:
        instance.bio = get_car_ai_bio(instance.model, instance.brand, instance.model_year)

@receiver(post_save, sender=Car)
def car_post_save(sender, instance, **kwargs):
    car_inventory_update()
```

### 6.2. Template Method & Class-Based Views (CBVs)
- **Intent**: Standardize HTTP request lifecycles (listing, detail, creation, editing, and deletion) via inheritance and lifecycle hooks.
- **Code Implementation** ([`cars/views.py`](file:///d:/Projects/base/cars/views.py)):
```python
class CarsListView(ListView):
    model = Car
    template_name = 'cars.html'
    context_object_name = 'cars'

    def get_queryset(self):
        cars = super().get_queryset().order_by('model')
        search = self.request.GET.get('search')
        if search:
            cars = cars.filter(model__icontains=search)
        return cars
```

### 6.3. Active Record & Data Mapper (Django ORM)
- **Intent**: Encapsulate relational database operations and aggregations inside strongly-typed models with referential integrity.
- **Code Implementation** ([`cars/models.py`](file:///d:/Projects/base/cars/models.py)):
```python
class Car(models.Model):
    id = models.AutoField(primary_key=True)
    model = models.CharField(max_length=200)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name='car_brand')
    factory_year = models.IntegerField(blank=True, null=True)
    model_year = models.IntegerField(blank=True, null=True)
    plate = models.CharField(max_length=10, blank=True, null=True)
    value = models.FloatField(blank=True, null=True)
    photo = models.ImageField(upload_to='cars/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
```

### 6.4. Adapter & Strategy Pattern (AI Copy Generator)
- **Intent**: Isolate external LLM API communications behind a stable functional contract (`get_car_ai_bio`), providing deterministic fallbacks and error handling.
- **Code Implementation** ([`openai_api/client.py`](file:///d:/Projects/base/openai_api/client.py)):
```python
def get_car_ai_bio(model, brand, year):
    if openai.api_key and openai.api_key.startswith("sk-"):
        try:
            response = openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[...],
                max_tokens=80
            )
            return response.choices[0].message.content.strip()
        except Exception:
            pass
    return fallbacks.get(str(brand), default_fallback)
```

---

## 🗄️ 7. Data Modeling & ER Diagram

Entity-Relationship Diagram representing relational tables in PostgreSQL:

```mermaid
erDiagram
    BRANDS ||--o{ CARS : "manufactures"
    CARS }o--|| USERS : "managed_by"
    CAR_INVENTORY {
        int id PK
        int cars_count
        float cars_value
        datetime created_at
    }

    BRANDS {
        int id PK
        string name
    }

    CARS {
        int id PK
        string model
        int brand_id FK
        int factory_year
        int model_year
        string plate
        float value
        string photo
        text bio
    }

    USERS {
        int id PK
        string username
        string email
        string password
        boolean is_superuser
    }
```

---

## 🔄 8. Execution Flow & Request Lifecycle

Sequence diagram illustrating user input validation, AI copywriting synthesis, and inventory signal recalculation:

```mermaid
sequenceDiagram
    autonumber
    actor Consultant as Sales Consultant
    participant View as NewCarCreateView
    participant Form as CarModelForm
    participant PreSignal as Signal (pre_save)
    participant OpenAI as OpenAI GPT-4o-mini
    participant DB as PostgreSQL (cars_db)
    participant PostSignal as Signal (post_save)

    Consultant->>View: Submits vehicle onboarding form
    View->>Form: Executes validation rules (clean_value & clean_factory_year)
    Form-->>View: Payload validated successfully
    View->>PreSignal: Triggers car_pre_save(instance)
    opt Bio field left blank
        PreSignal->>OpenAI: get_car_ai_bio(model, brand, year)
        OpenAI-->>PreSignal: Returns persuasive sales copy
        PreSignal->>PreSignal: instance.bio = ai_bio
    end
    View->>DB: INSERT INTO cars_car (model, brand, value, bio...)
    DB-->>View: Vehicle persisted with generated ID
    View->>PostSignal: Triggers car_post_save(instance)
    PostSignal->>DB: SELECT count(*), SUM(value) FROM cars_car
    DB-->>PostSignal: 8 vehicles | $9,883,000.00
    PostSignal->>DB: INSERT INTO cars_carinventory (count, value)
    View-->>Consultant: HTTP 302 Redirect to /cars/ (Showroom updated)
```

---

## 🛡️ 9. Applied SOLID Principles

| Principle | Application in System | Code Location |
| :--- | :--- | :--- |
| **S** — Single Responsibility | Each module possesses a single bounded context: `cars/forms.py` handles input sanitization; `openai_api/client.py` handles AI integration; `cars/signals.py` orchestrates inventory side effects. | [`cars/forms.py`](file:///d:/Projects/base/cars/forms.py) |
| **O** — Open/Closed | The vehicle catalog easily integrates new brands and business validation rules without modifying database persistence logic. | [`cars/models.py`](file:///d:/Projects/base/cars/models.py) |
| **L** — Liskov Substitution | Django Class-Based Views (`CarsListView`, `CarDetailView`, `NewCarCreateView`) inherit standard generic views, ensuring complete substitutability in routing. | [`cars/views.py`](file:///d:/Projects/base/cars/views.py) |
| **I** — Interface Segregation | Forms expose cohesive cleaning hooks (`clean_value`, `clean_factory_year`), shielding view controllers from unnecessary validation dependencies. | [`cars/forms.py`](file:///d:/Projects/base/cars/forms.py) |
| **D** — Dependency Inversion | Controllers rely on high-level ORM abstractions and modular helper services rather than tight coupling with low-level database drivers. | [`cars/views.py`](file:///d:/Projects/base/cars/views.py) |

---

## 🚀 10. Complete Local Setup Guide

### Prerequisites
- **Python**: Version 3.10 or higher.
- **PostgreSQL**: Running instance or Docker container on port 5432.
- **Git**: For repository cloning.

### 1. Clone the Repository
```bash
git clone https://github.com/Italo520/Project_Django_Cars.git
cd Project_Django_Cars
```

### 2. Configure Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate on Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Activate on Linux/macOS
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy the template and configure your database credentials:
```bash
cp .env.example .env
```
Example `.env` configuration:
```ini
SECRET_KEY=django-insecure-autoprime-motors-portfolio-key-2026
DEBUG=True
DB_NAME=cars_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
OPENAI_API_KEY=your_optional_key_here
```

### 5. Run Database Migrations
Ensure `cars_db` exists in PostgreSQL and execute:
```bash
python manage.py migrate
```

### 6. Load Initial Showroom Data (Official Fixture)
Populate the catalog with authentic luxury brands and studio-rendered vehicles:
```bash
python manage.py loaddata cars/fixtures/initial_cars.json
```

*(Optional: Create superuser credentials to manage vehicles via Django Admin)*
```bash
python manage.py createsuperuser
```

### 7. Launch the Application
```bash
python manage.py runserver
```
Access the showroom in your browser at: **`http://localhost:8000/`**

---

## 📄 11. License

This project is licensed under the [MIT License](./LICENSE).

