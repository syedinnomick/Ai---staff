# API Contract - AI Staff Scheduling System

This document defines the REST API endpoints for the backend system.

---

## 1. Generate Schedule  
**Endpoint:** `/api/schedule/generate`  
**Method:** `POST`  
**Description:** AI engine generates shifts based on staff and rules.  

**Request Body:**
{
  "start_date": "2025-07-21",
  "end_date": "2025-07-27"
}

**Response:**
{
  "message": "Schedule generated successfully",
  "shifts_created": 42
}

---

## 2. View Schedule  
**Endpoint:** `/api/schedule`  
**Method:** `GET`  
**Description:** Returns the current schedule for all staff or filtered by staff/date.

**Query Params (optional):**
- `date`: Filter by date (e.g., `?date=2025-07-23`)
- `staff_id`: Filter by staff (e.g., `?staff_id=101`)

**Response:**
[
  {
    "id": 1,
    "staff_id": 101,
    "date": "2025-07-23",
    "shift_type": "Night",
    "department": "ICU"
  },
  {
    "id": 2,
    "staff_id": 102,
    "date": "2025-07-23",
    "shift_type": "Day",
    "department": "Radiology"
  }
]

---

## 3. Create Staff  
**Endpoint:** `/api/staff`  
**Method:** `POST`  
**Description:** Admin creates a new staff member.

**Request Body:**
{
  "name": "Dr. Fatin",
  "role": "Doctor",
  "department": "Cardiology",
  "specialty": "Cardiologist"
}

**Response:**
{
  "message": "Staff created successfully",
  "staff_id": 107
}

---

## 4. View All Staff  
**Endpoint:** `/api/staff`  
**Method:** `GET`  
**Description:** Returns all staff members.

**Response:**
[
  {
    "id": 101,
    "name": "Nurse Asha",
    "role": "Nurse",
    "department": "ICU",
    "specialty": "Intensivist"
  },
  {
    "id": 102,
    "name": "Dr. Fatin",
    "role": "Doctor",
    "department": "Cardiology",
    "specialty": "Cardiologist"
  }
]

---

## 5. Submit Leave Request  
**Endpoint:** `/api/leave-request`  
**Method:** `POST`  
**Description:** Staff applies for leave.

**Request Body:**
{
  "staff_id": 101,
  "from_date": "2025-07-25",
  "to_date": "2025-07-26"
}

**Response:**
{
  "message": "Leave request submitted",
  "status": "pending"
}

---

## 6. Submit Shift Swap Request  
**Endpoint:** `/api/swap-request`  
**Method:** `POST`  
**Description:** Staff requests a shift swap with another.

**Request Body:**
{
  "from_staff_id": 101,
  "to_staff_id": 102,
  "shift_id": 88
}

**Response:**
{
  "message": "Swap request submitted",
  "status": "pending"
}

---

## 7. View Leave Requests (Admin)  
**Endpoint:** `/api/admin/leave-requests`  
**Method:** `GET`  
**Description:** Admin views all leave requests.

**Response:**
[
  {
    "id": 1,
    "staff_id": 101,
    "from_date": "2025-07-25",
    "to_date": "2025-07-26",
    "status": "pending"
  }
]

---

## 8. View Swap Requests (Admin)  
**Endpoint:** `/api/admin/swap-requests`  
**Method:** `GET`  
**Description:** Admin views all swap requests.

**Response:**
[
  {
    "id": 12,
    "from_staff_id": 101,
    "to_staff_id": 102,
    "shift_id": 88,
    "status": "pending"
  }
]
