"""
Script to import donor data from CSV file
Run this with: python import_data.py
"""
import os
import sys
import django
from datetime import datetime

# Setup Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'BloodDonation.settings')
django.setup()

from donor.models import Donor
import csv

def import_donors_from_csv(csv_file_path):
    """Import donors from CSV file"""
    
    if not os.path.exists(csv_file_path):
        print(f"Error: CSV file not found at {csv_file_path}")
        return
    
    imported_count = 0
    skipped_count = 0
    
    print(f"Reading CSV file: {csv_file_path}")
    
    with open(csv_file_path, 'r', encoding='utf-8') as file:
        csv_reader = csv.DictReader(file)
        
        for row in csv_reader:
            try:
                # Check if donor already exists
                if Donor.objects.filter(donor_id=row['donor_id']).exists():
                    skipped_count += 1
                    continue
                
                # Parse the date
                created_date = datetime.strptime(row['created_at'], '%Y-%m-%d').date()
                
                # Create donor
                donor = Donor.objects.create(
                    donor_id=row['donor_id'],
                    name=row['name'],
                    email=row['email'],
                    password=row['password'],
                    contact_number=row['contact_number'],
                    city=row['city'],
                    blood_group=row['blood_group'],
                    availability=row['availability'],
                    months_since_first_donation=int(row['months_since_first_donation']),
                    number_of_donation=int(row['number_of_donation']),
                    pints_donated=int(row['pints_donated']),
                    created_at=created_date
                )
                
                imported_count += 1
                
                if imported_count % 100 == 0:
                    print(f"Imported {imported_count} donors...")
                    
            except Exception as e:
                print(f"Error importing donor {row.get('donor_id', 'unknown')}: {str(e)}")
                skipped_count += 1
                continue
    
    print(f"\nImport completed!")
    print(f"Successfully imported: {imported_count} donors")
    print(f"Skipped: {skipped_count} donors (duplicates or errors)")

if __name__ == '__main__':
    # Path to the CSV file
    csv_file = r'C:\Users\upadh\Downloads\archive\blood_donor_dataset.csv'
    
    print("Starting donor data import...")
    import_donors_from_csv(csv_file)
