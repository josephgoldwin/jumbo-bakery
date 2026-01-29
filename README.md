# Jumbo Bakery Project

A Flask-based e-commerce application for a bakery using MySQL.

## Setup Instructions

1.  **Install Python Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Database Setup**:
    - Ensure you have a MySQL server running (e.g., XAMPP, MySQL Workbench).
    - Create a database named `jumbo_bakery`.
    - Run the `schema.sql` script to create tables and dummy data.
    - Update `.env` file with your MySQL credentials (password etc.).
    - **ALTERNATIVE**: Update `.env` with your credentials, then run:
      ```bash
      python setup_db.py
      ```

3.  **Run the Application**:
    ```bash
    python app.py
    ```

4.  **Access the App**:
    - Open your browser and go to `http://127.0.0.1:5000`.

## Deployment (Render.com)

1.  Push the code to GitHub.
2.  Create a new Web Service on Render.
3.  Connect your repository.
4.  Render will auto-detect Python.
5.  Add Environment Variables in Render settings matching your `.env` (or use a cloud MySQL provider).
6.  The Start Command will be `gunicorn app:app`.
