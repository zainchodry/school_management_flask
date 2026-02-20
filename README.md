# EduManage - Flask School Management System

EduManage is a comprehensive, modern, and role-based School Management System built with Python and Flask. It provides dedicated interfaces and functionalities for Administrators, Teachers, and Students, streamlining academic and financial operations within an educational institution.

## 🌟 Features

*   **Role-Based Access Control (RBAC):**
    *   **Admin:** Full access to manage users, classes, subjects, enrollments, and fee structures.
    *   **Teacher:** Access to view assigned classes, students, and subjects.
    *   **Student:** Access to personal academic profile, fee status, and payment history.
*   **Modern User Interface:** A beautiful, responsive design system utilizing custom CSS, dynamic sidebars, and smooth animations.
*   **Academic Management:**
    *   Manage Classes and Sections.
    *   Manage Subjects and assignments.
    *   Enroll Students and onboard Teachers.
*   **Financial Management:**
    *   Create and manage Fee Structures (e.g., Annual Tuition, Lab Fees).
    *   Assign fees to specific students.
    *   Record and track payments (Cash, Bank Transfer, Card) with real-time balance calculations.
*   **Secure Authentication:** User registration, login, secure password hashing, profile updates, and password reset flows.

## 🛠️ Technology Stack

*   **Backend:** Python 3, Flask
*   **Database:** SQLite (Default) via SQLAlchemy ORM
*   **Authentication:** Flask-Login
*   **Forms & Validation:** Flask-WTF, WTForms, email-validator
*   **Frontend:** HTML5, CSS3, Jinja2 Templating
*   **Icons:** Phosphor Icons

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

*   Python 3.8 or higher installed on your system.
*   `pip` (Python package installer).

### Installation

1.  **Clone the repository (or navigate to the project directory):**
    ```bash
    cd school_management_flask
    ```

2.  **Create a virtual environment:**
    ```bash
    python3 -m venv venv
    ```

3.  **Activate the virtual environment:**
    *   On Linux/macOS:
        ```bash
        source venv/bin/activate
        ```
    *   On Windows:
        ```bash
        venv\Scripts\activate
        ```

4.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

1.  **Start the development server:**
    Ensure your virtual environment is activated, then run:
    ```bash
    python3 run.py
    ```

2.  **Access the application:**
    Open your web browser and navigate to:
    ```
    http://127.0.0.1:5000/
    ```

3.  **Default Admin Account:**
    Upon the first run, the database is automatically initialized and a default admin account is created.
    *   **Email:** `admin@school.com`
    *   **Password:** `password`

## 📁 Project Structure

```text
school_management_flask/
├── app/
│   ├── __init__.py          # Application factory
│   ├── extensions.py        # Flask extensions (DB, LoginManager, etc.)
│   ├── models.py            # SQLAlchemy database models
│   ├── forms.py             # WTForms defined here
│   ├── routes/              # Application routing blueprints
│   │   ├── auth_routes.py   # Login, register, passwords
│   │   ├── core_routes.py   # Dashboards, classes, subjects, people
│   │   └── fee_routes.py    # Fee structures, student fees, payments
│   ├── static/
│   │   └── css/
│   │       └── style.css    # Global stylesheet and design system
│   ├── templates/           # Jinja2 HTML templates
│   │   ├── auth/            # Authentication screens
│   │   ├── core/            # CRUD screens for academics and users
│   │   ├── dashboard/       # Role-specific dashboard layouts
│   │   ├── fees/            # Financial management screens
│   │   └── base.html        # Main layout and sidebar wrapper
│   └── utils/
│       ├── decorators.py    # @role_required decorator
│       └── tokens.py        # Password reset token generation
├── config.py                # Environment and app configuration
├── requirements.txt         # Project dependencies
└── run.py                   # Application entry point
```

## 📝 License

This project is open-source and available for educational and personal use.
