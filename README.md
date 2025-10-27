# Online-Blood-Donation-Management-System-in-Python-Django

Blood Donation is essential for people in urgent need of it, which can save millions of patients. This is a complete Blood Donation Management System developed using Python and Django.

## About the Blood Donation Management System

The patients in need of blood can request the blood. Users can register themselves to become a donor. All users can also see all the donor lists according to different blood groups and the list of all the requested blood by different users or patients. The patients who need the blood can contact the available donors of the same blood group and city. This will help many people who need blood.

## Features

- 🔍 **Find Donors**: Search for donors by blood group and city
- 📝 **Register as Donor**: Users can register themselves to become a donor
- 🩸 **Request Blood**: Patients can submit blood requests with their details
- 📊 **View Statistics**: Dashboard showing total donors, available donors, and pending requests
- 🎨 **Modern UI**: Beautiful and responsive user interface
- 🔒 **Data Management**: Efficient database management with Django ORM

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Navigate to the project directory**
   ```bash
   cd Online-Blood-Donation-Management-System-in-Python-Django-main
   ```

2. **Install Django**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Import donor data from CSV** (Optional)
   ```bash
   python import_data.py
   ```
   Note: Update the CSV file path in `import_data.py` if your CSV file is in a different location.

5. **Create a superuser for admin access** (Optional)
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main application: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
Online-Blood-Donation-Management-System-in-Python-Django-main/
│
├── BloodDonation/              # Main project directory
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL configuration
│   └── wsgi.py                 # WSGI configuration
│
├── donor/                      # Donor app
│   ├── models.py               # Database models (Donor, BloodRequest)
│   ├── views.py                # View functions
│   ├── urls.py                 # App URL configuration
│   └── admin.py                # Admin configuration
│
├── templates/donor/            # HTML templates
│   ├── base.html               # Base template
│   ├── home.html               # Home page
│   ├── donor_list.html         # Donor listing
│   ├── register_donor.html     # Donor registration
│   ├── blood_request_list.html # Blood request listing
│   └── create_blood_request.html # Create blood request
│
├── manage.py                   # Django management script
├── import_data.py              # CSV import script
├── requirements.txt            # Python dependencies
└── db.sqlite3                  # SQLite database

```

## Usage

### For Donors
1. Click on "Register as Donor" from the navigation menu
2. Fill in your details (Donor ID, Name, Email, Contact, City, Blood Group)
3. Select your availability status
4. Click "Register as Donor" to complete registration

### For Patients/Requesters
1. Click on "Request Blood" from the navigation menu
2. Fill in your details and hospital information
3. Select the required blood group and urgency level
4. Submit the request

### Finding Donors
1. Click on "Find Donors" from the navigation menu
2. Filter by blood group and/or city
3. View available donors with their contact information
4. Contact donors directly using the provided information

## Technologies Used

- **Python**: Backend programming language
- **Django**: Web framework
- **SQLite**: Database
- **HTML/CSS**: Frontend styling
- **Bootstrap-inspired UI**: Modern and responsive design

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## License

This project is available under the MIT License.
