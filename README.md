# SecureAuth - User Authentication System

A modern and secure user authentication web application built with Flask. This project provides complete user management with role-based access control (Admin and User roles).

## Project Description

SecureAuth is a web-based authentication system that allows users to register, login, and manage their accounts securely. The application includes two types of users: **Admin** and **User**, each with different permissions and access levels.

The project uses Flask (a Python web framework) for the backend, SQLite for the database, and Bootstrap 5 for a beautiful and responsive user interface with smooth animations.

## Features

### User Authentication
- **User Registration**: Create new accounts with email and password
- **User Login**: Secure login with username or email
- **Remember Me**: Option to stay logged in for 7 days
- **Logout**: Secure session termination

### Password Security
- **Password Requirements**: Strong password validation (uppercase, lowercase, numbers, special characters)
- **Password Hashing**: All passwords are encrypted using Bcrypt
- **Change Password**: Users can change their password anytime
- **Forgot Password**: Reset password using OTP verification (simplified for learning)
- **Show/Hide Password**: Toggle password visibility while typing

### Role-Based Access Control
- **Admin Role**: Full access to admin panel and user management
- **User Role**: Standard user access to personal dashboard
- **Role Selection**: Choose between Admin or User during registration and login
- **Role Verification**: Users can only login with their assigned role

### Security Features
- **Account Lockout**: Account gets locked for 30 minutes after 5 failed login attempts
- **Rate Limiting**: Prevents spam and brute force attacks
- **Session Management**: Secure session handling with Flask-Login
- **Email Verification Status**: Track verified email addresses

### Admin Panel
- **View All Users**: See complete list of registered users
- **User Management**: Activate/deactivate user accounts
- **Role Management**: Change user roles between Admin and User
- **User Statistics**: View registration dates, last login, and account status

### User Dashboard
- **Profile View**: See personal information and account details
- **Quick Actions**: Access to change password and view profile
- **Account Statistics**: View account creation date and last login time

### User Interface
- **Modern Design**: Clean and professional UI with Bootstrap 5
- **Responsive Layout**: Works on desktop, tablet, and mobile devices
- **Smooth Animations**: Eye-catching animations for better user experience
- **Flash Messages**: Clear success and error messages
- **Custom Error Pages**: 404 and 500 error pages

## How to Run This Project

### Prerequisites
Before running the project, make sure you have installed:
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Download the Project
```bash
cd Desktop
cd signup_login_app
```

### Step 2: Create Virtual Environment
```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

**For Mac/Linux:**
```bash
source venv/bin/activate
```

**For Windows:**
```bash
venv\Scripts\activate
```

### Step 4: Install Required Packages
```bash
pip install -r requirements.txt
```

### Step 5: Run the Application
```bash
python app.py
```

### Step 6: Open in Browser
Open your web browser and go to:
```
http://localhost:5001
```

## Demo Accounts

The application automatically creates two demo accounts for testing:

### Admin Account
- **Username**: `admin`
- **Password**: `Admin@123`
- **Access**: Full admin panel access

### User Account
- **Username**: `user`
- **Password**: `User@123`
- **Access**: Standard user dashboard

## Project Structure

```
signup_login_app/
├── app.py                  # Main application file
├── models.py               # Database models
├── forms.py                # Form definitions
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── templates/              # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── profile.html
│   ├── admin.html
│   ├── change_password.html
│   ├── forgot_password.html
│   ├── 404.html
│   └── 500.html
├── static/                 # Static files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
└── instance/               # Database folder
    └── users.db

```

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLite
- **Authentication**: Flask-Login
- **Password Hashing**: Flask-Bcrypt
- **Forms**: Flask-WTF, WTForms
- **Rate Limiting**: Flask-Limiter
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5
- **Icons**: Bootstrap Icons
- **Animations**: Animate.css

## Important Notes

1. This project uses a simplified OTP system for learning purposes. In production, you should use real email/SMS services.
2. The database file (`users.db`) is automatically created when you first run the application.
3. The first user to register will automatically become an Admin.
4. Rate limiting is set to prevent abuse - if you see "Redirecting" messages, wait a few minutes.

## Password Requirements

When creating an account, your password must have:
- At least 8 characters
- At least one uppercase letter (A-Z)
- At least one lowercase letter (a-z)
- At least one number (0-9)
- At least one special character (!@#$%^&*(),.?":{}|<>)

## Troubleshooting

### Problem: "Database locked" error
**Solution**: Delete the `instance/users.db` file and restart the application.

### Problem: Cannot login
**Solution**: Make sure you selected the correct role (Admin/User) in the segmented control before logging in.

### Problem: Too many redirects
**Solution**: You hit the rate limit. Wait a few minutes and try again.

## Developer

Created as a college-level project to demonstrate:
- User authentication and authorization
- Role-based access control
- Secure password management
- Modern web application design
- Database management
- Form validation

---

**Note**: This is an educational project. For production use, additional security measures should be implemented.

# signup_login_app
