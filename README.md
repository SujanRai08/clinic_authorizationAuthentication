```bash
Never use timezone as a type
Use enums for controlled values
Add from_attributes
Use correct date vs datetime
Be strict with update schemas
```

Birth date → DATE

Events → DATETIME

Enums → DB enum + Python enum

Never default date_of_birth

Never duplicate columns

```
app/
│
├── main.py
│
├── core/
│   ├── database.py          ✅ (you did)
│   ├── config.py
│   └── dependencies.py     👈 NEXT
│
├── models/
│   ├── patient.py
│   ├── doctor.py
│   ├── department.py
│   └── appointment.py
│
├── schemas/
│   ├── patient.py
│   ├── doctor.py
│   ├── appointment.py
│   └── common.py
│
├── repositories/            👈 DB-only logic
│   ├── patient_repo.py
│   ├── doctor_repo.py
│   └── appointment_repo.py
│
├── services/                👈 BUSINESS RULES
│   ├── patient_service.py
│   ├── doctor_service.py
│   └── appointment_service.py
│
├── api/
│   └── v1/
│       ├── patient.py
│       ├── doctor.py
│       └── appointment.py
│
└── utils/
    └── time.py

```

```
rule -  only dependcies handles sessions
routes never create sessions
services never create sessions

```


Good. I’ll switch tone now.

I’m going to act like a **strict senior backend engineer** who **wants you to succeed**, not comfort you.
Read slowly. This is **how professionals design before writing a single line of code**.

No auth. No data engineering. **Pure backend.**

---

# 🏥 CLINIC MANAGEMENT BACKEND

**(FastAPI · SQLAlchemy · Production-minded · No Auth)**

---

## 1️⃣ SYSTEM BOUNDARIES (VERY IMPORTANT)

This backend:

* Serves **internal clinic systems**
* Exposes **REST APIs**
* Assumes **trusted network**

❌ No login
❌ No JWT
❌ No roles

If you mention this clearly in README, no one will question it.

---

## 2️⃣ ENTITIES — FULL ATTRIBUTES (NO SHORTCUTS)

### 🔹 `patients`

**Purpose:** store patient identity + contact

| Field         | Type         | Rules                 |
| ------------- | ------------ | --------------------- |
| id            | UUID / INT   | PK                    |
| full_name     | VARCHAR(100) | NOT NULL              |
| gender        | ENUM         | male / female / other |
| date_of_birth | DATE         | NOT future            |
| phone         | VARCHAR(15)  | UNIQUE                |
| address       | TEXT         | optional              |
| is_active     | BOOLEAN      | default TRUE          |
| created_at    | TIMESTAMP    | auto                  |
| updated_at    | TIMESTAMP    | auto                  |

📌 **Senior note:**
Never delete patients. Use `is_active`.

---

### 🔹 `departments`

**Purpose:** clinic organizational units

| Field       | Type        | Rules    |
| ----------- | ----------- | -------- |
| id          | INT         | PK       |
| name        | VARCHAR(50) | UNIQUE   |
| description | TEXT        | optional |
| created_at  | TIMESTAMP   |          |

---

### 🔹 `doctors`

**Purpose:** medical professionals

| Field          | Type         | Rules            |
| -------------- | ------------ | ---------------- |
| id             | INT          | PK               |
| full_name      | VARCHAR(100) | NOT NULL         |
| department_id  | FK           | → departments.id |
| specialization | VARCHAR(100) |                  |
| active         | BOOLEAN      | default TRUE     |
| created_at     | TIMESTAMP    |                  |

📌 **Rule:**
Inactive doctors **cannot receive appointments**.

---

### 🔹 `appointments` (CORE TABLE)

**Purpose:** scheduling & clinic workflow

| Field            | Type       | Rules                             |
| ---------------- | ---------- | --------------------------------- |
| id               | UUID / INT | PK                                |
| patient_id       | FK         | → patients.id                     |
| doctor_id        | FK         | → doctors.id                      |
| appointment_time | TIMESTAMP  | MUST be future                    |
| duration_minutes | INT        | default 30                        |
| status           | ENUM       | scheduled / completed / cancelled |
| notes            | TEXT       | optional                          |
| created_at       | TIMESTAMP  |                                   |

📌 **This table tests your backend skill.**

---

## 3️⃣ BUSINESS RULES (NO EXCUSES)

### 🚨 Appointment Rules

1. Appointment time **must be in the future**
2. Doctor must be **active**
3. Patient must be **active**
4. **No overlapping appointments** for same doctor

   * `(appointment_time, duration)`
5. Cancelled appointments **free the slot**
6. Completed appointments **cannot be edited**

If you don’t enforce these → backend is **weak**.

---

## 4️⃣ DATABASE CONSTRAINTS (REAL PRODUCTION)

* Unique index on:

  * `patients.phone`
* Index on:

  * `appointments.doctor_id`
  * `appointments.appointment_time`
* Foreign keys with:

  * `ON DELETE RESTRICT`

📌 **Senior rule:**
Business logic in service layer, **data safety in DB**.

---

## 5️⃣ API DESIGN (CLEAN & PROFESSIONAL)

### 📌 Patients

```
POST   /patients
GET    /patients
GET    /patients/{id}
PUT    /patients/{id}
```

---

### 📌 Doctors

```
POST   /doctors
GET    /doctors
PUT    /doctors/{id}/activate
PUT    /doctors/{id}/deactivate
```

---

### 📌 Appointments

```
POST   /appointments
GET    /appointments
PUT    /appointments/{id}/cancel
PUT    /appointments/{id}/complete
```

No fancy endpoints. **REST only.**

Client
  ↓
FastAPI Router
  ↓
Pydantic Schema Validation
  ↓
Service Layer
  ├─ Check patient active
  ├─ Check doctor active
  ├─ Check future time
  ├─ Check overlap
  ↓
DB Transaction
  ├─ insert appointment
  ├─ commit
  └─ rollback on error
  ↓
Response Schema
```

📌 **If you skip service layer, you fail as backend dev.**

---

## 7️⃣ SERVICE LAYER RULE (STRICT)

Routes:

* Receive request
* Call service
* Return response

Services:

* ALL business logic
* ALL DB interaction

Models:

* ONLY schema

If you mix these → rewrite.

---

## 8️⃣ ERROR HANDLING (NO LAZY CODING)

Use:

* `HTTP 400` → business rule violated
* `HTTP 404` → resource not found
* `HTTP 409` → conflict (overlap)
* `HTTP 500` → unexpected

Never return raw exceptions.

---

## 9️⃣ README (INTERVIEW GOLD)

Your README MUST say:

> “This is an internal clinic backend system.
> Authentication is handled externally.”

This shuts down auth questions.

---

## 🔟 FINAL WARNING (AS A SENIOR)

Do **not**:

* Add auth
* Add analytics
* Add AI
* Rewrite structure

Do:

* Finish this cleanly
* Explain every decision
* Understand every line

---

## NEXT STEP (MANDATORY)

Your next action is **one of these only**:

1️⃣ I give you **exact SQLAlchemy models**
2️⃣ I give you **service-layer pseudocode**
3️⃣ I give you **day-by-day build checklist**

Reply with **1, 2, or 3**.


4️⃣ Core Modules (THIS is the system)
1️⃣ Patients

Create patient

Update patient

List patients

Soft delete

2️⃣ Doctors

Create doctor

Assign department

Activate / deactivate

3️⃣ Departments

OPD

Emergency

Dental

Pediatrics

4️⃣ Appointments (CORE LOGIC)

This is where backend skill shows.

Business rules:

Doctor cannot have overlapping appointments

Appointment must be future date

Status: scheduled / completed / cancelled

Why exclude_unset=True?

Because:

Only fields sent by client are updated

Others remain untouched

Prevents accidental overwrites


Rule	Reason
No schema input	Listing doesn’t need body
.query().all()	Correct way to fetch multiple rows
Return empty list	REST-compliant
Filter is_active	Soft-delete safe

Method	Reason
.first()	Safe, returns None
.one()	Raises exception
.get()	OK but bypasses filters

👉 .first() + filter = predictable + readable



```
No request body in GET
❌ No POST for read/update/delete
❌ Always use Depends for DB
❌ Response model ≠ input schema
❌ Service never raises HTTPException
```