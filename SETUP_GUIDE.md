# Quick Setup Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Create Database Tables

```bash
python manage.py makemigrations
python manage.py migrate
```

## Step 3: Import Donor Data from CSV (Optional)

Update the CSV file path in `import_data.py` (currently points to `C:\Users\upadh\Downloads\archive\blood_donor_dataset.csv`), then run:

```bash
python import_data.py
```

This will import all 10,000+ donors from the CSV file into your database.

## Step 4: Create Admin User (Optional)

```bash
python manage.py createsuperuser
```

Enter username, email, and password when prompted.

## Step 5: Run the Server

```bash
python manage.py runserver
```

## Step 6: Access the Application

- **Main App**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Features Available

1. **Home**: View statistics and dashboard
2. **Find Donors**: Search donors by blood group and city
3. **Register as Donor**: Create a donor profile
4. **Blood Requests**: View all pending blood requests
5. **Request Blood**: Submit a new blood request

## Troubleshooting

### If you get "No module named 'django'"
- Make sure you've installed Django: `pip install django`

### If migrations fail
- Delete `db.sqlite3` and run migrations again

### If import_data.py fails
- Check the CSV file path in `import_data.py`
- Make sure the CSV file exists and has the correct format

## Testing the Application

1. Visit the home page to see statistics
2. Try searching for donors by blood group (e.g., A+, O-)
3. Register a new donor account
4. Create a blood request
5. View all pending requests

Enjoy using the Blood Donation Management System! 🩸
