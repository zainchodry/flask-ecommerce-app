# 🛒 Flask E-Commerce Mini App

A mini E-commerce application built with **Flask**, designed to simulate
real-world e-commerce workflows.\
It includes **user authentication, product management, shopping cart,
checkout, and order history**.\
Admins can manage products through a dashboard, while users can browse
products, add them to cart, and place orders.

------------------------------------------------------------------------

## 🚀 Features

### 👤 User Features

-   Register and login with **Flask-Login**
-   Browse product catalog
-   Add/remove products from the cart
-   Checkout with cart summary
-   View order history
-   Secure password storage using **Werkzeug Hashing**

### 🔑 Admin Features

-   Admin-only dashboard
-   Add, edit, delete products
-   Manage stock & prices

------------------------------------------------------------------------

## 🛠 Tech Stack

-   **Flask** (Backend)
-   **Flask-Login** (Authentication)
-   **Flask-SQLAlchemy** (ORM & Database)
-   **Bootstrap 5** (UI/Styling)
-   **SQLite** (Default database, can switch to MySQL/Postgres)

------------------------------------------------------------------------

## ⚙️ Installation

1.  Clone the repository:

    ``` bash
    git clone https://github.com/yourusername/flask-ecommerce-app.git
    cd flask-ecommerce-app
    ```

2.  Create & activate a virtual environment:

    ``` bash
    python3 -m venv venv
    source venv/bin/activate   # Linux/Mac
    venv\Scripts\activate    # Windows
    ```

3.  Install dependencies:

    ``` bash
    pip install -r requirements.txt
    ```

4.  Set environment variables (Linux/Mac):

    ``` bash
    export FLASK_APP=run.py
    export FLASK_ENV=development
    ```

    On Windows (PowerShell):

    ``` powershell
    set FLASK_APP=run.py
    set FLASK_ENV=development
    ```

5.  Initialize the database:

    ``` bash
    flask shell
    >>> from app.extenshions import db
    >>> from app.models import User
    >>> db.create_all()
    >>> admin = User(username="admin", email="admin@gmail.com", password="hashed_password", is_admin=True)
    >>> db.session.add(admin)
    >>> db.session.commit()
    >>> exit()
    ```

6.  Run the server:

    ``` bash
    flask run
    ```

7.  Open in browser:

        http://127.0.0.1:5000

------------------------------------------------------------------------

## 📂 Project Structure

    ecommerce-app-flask/
    │── app/
    │   ├── __init__.py       # App factory
    │   ├── models.py         # Database models (User, Product, Order, etc.)
    │   ├── extenshions.py    # db, login_manager, etc.
    │   ├── admin/            # Admin routes (dashboard, add/edit/delete product)
    │   ├── auth/             # Authentication routes (login, register, logout)
    │   ├── shop/             # Shop routes (index, cart, checkout, orders)
    │── templates/            # HTML templates
    │── static/               # Static files (CSS, JS, images)
    │── config.py             # Configurations
    │── run.py                # Entry point
    │── requirements.txt      # Dependencies
    │── README.md             # Documentation

------------------------------------------------------------------------

## 🔑 Default Admin Account

-   **Email:** `admin@gmail.com`
-   **Password:** `your_password_here`

------------------------------------------------------------------------

## 📸 Screenshots

*Add screenshots here (dashboard, product page, cart, etc.)*

------------------------------------------------------------------------

## 🤝 Contributing

1.  Fork the project
2.  Create a feature branch (`git checkout -b feature-branch`)
3.  Commit your changes (`git commit -m 'Add new feature'`)
4.  Push to the branch (`git push origin feature-branch`)
5.  Open a Pull Request

------------------------------------------------------------------------

## 📜 License

This project is licensed under the MIT License.