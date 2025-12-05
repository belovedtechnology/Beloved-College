# Beloved College Website

**Author:** Paul Victor  
**GitHub:** [Vickoboy](https://github.com/Vickoboy)

**Beloved College** is a fully responsive school management system website built using **Django (Python)**, **JavaScript**, **Bootstrap**, and **SQLite**.  
Our motto: *"Knowledge for All Nations"*.

This project was created as the **final project** for [CS50’s Web Programming with Python and JavaScript](https://cs50.harvard.edu/web/2020/).

---

## Distinctiveness and Complexity

This project is distinct from other CS50W projects and demonstrates complexity in several ways:

1. **Dynamic Content:**
   * News, Gallery, and Departments are served dynamically from the database.
   * News items have individual detail pages with image support.
   * Departments are stored in the database and selectable in forms.

2. **User Interaction & Role-Based Access:**
   * Two independent authentication systems for **Staff** and **Students**.
   * Role-based dashboards with access restrictions (e.g., only super staff can register other staff).
   * Contact form with database storage and success messages.
   * Staff can add assessments, assignments, and view students.
   * Students can view assessments and assignments assigned to them.

3. **Responsive Design:**
   * Fully mobile-responsive using **Bootstrap 5**.
   * Homepage carousel (slider) with dynamic captions.
   * Gallery modal (lightbox) for enlarging images.
   * Responsive navigation bar with collapsible mobile menu.

4. **Professional UI & UX:**
   * Cards for Departments, News, and Gallery with hover effects.
   * Footer visible on all pages for consistent branding.

5. **Scalability & Maintainability:**
   * Easily extendable with more news items, departments, gallery images, or additional pages.
   * Database-driven approach allows future admin-managed content updates.
   * Custom decorators ensure clean permission management.

This demonstrates both **distinctiveness** (not a social network or e-commerce clone) and **complexity** (dynamic content, forms, multi-role dashboards, modals, and responsive design).

---

## File Structure

```
.
├── README.md
├── beloved_college
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── db.sqlite3
├── main
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── decorators.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── utils.py
│   ├── views.py
│   ├── templates/
│   │   ├── main/
│   │   │   ├── home.html
│   │   │   ├── about.html
│   │   │   ├── gallery.html
│   │   │   ├── departments.html
│   │   │   ├── admission.html
│   │   │   ├── news.html
│   │   │   ├── news_details.html
│   │   │   ├── contact.html
│   │   │   ├── register_staff.html
│   │   │   ├── register_student.html
│   │   │   ├── staff_dashboard.html
│   │   │   ├── student_dashboard.html
│   │   │   └── ...
│   └── static/
│       ├── css/
│       ├── js/
│       └── images/
├── media/
├── manage.py
└── requirements.txt
```

---

## How to Run the Application

1. **Clone the repository:**

```bash
git clone https://github.com/Vickoboy/beloved_college.git
```

2. **Create and activate a virtual environment:**

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Apply migrations:**

```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create a superuser for admin panel:**

```bash
python manage.py createsuperuser
```

6. **Run the development server:**

```bash
python manage.py runserver
```

7. **Visit the website:**

```
http://127.0.0.1:8000/
```

---

## Additional Information

* **Admin Panel:** Add News, Gallery images, and manage Departments via Django admin (`/admin/`).  
* **Media Files:** Images are stored in `media/` if MEDIA_ROOT is configured.  
* **Python & Django Versions:**  
  - Python 3.12 recommended  
  - Django 3.1  
* **Static Files:** CSS and images are in `main/static/`  
* **Responsive:** Fully mobile-responsive using Bootstrap 5  

---

## Requirements

```
Django==3.1
pillow
```

---

## Features at a Glance

* Homepage with **carousel slider**  
* Dynamic **News system** with detail pages and images  
* **Gallery** with modal lightbox for enlarging images  
* Departments page with responsive cards  
* Staff & Student **dashboards** with role-based access  
* Registration forms for Staff and Students  
* Contact form with database storage  
* Fully responsive on mobile, tablet, and desktop  

---

**Beloved College Website** demonstrates both the **distinctiveness** and **complexity** required for CS50W final project submission.
