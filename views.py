from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Donor, BloodRequest

def home(request):
    total_donors = Donor.objects.count()
    available_donors = Donor.objects.filter(availability='Yes').count()
    pending_requests = BloodRequest.objects.filter(status='Pending').count()
    blood_groups = Donor.objects.values('blood_group').distinct().count()
    
    context = {
        'total_donors': total_donors,
        'available_donors': available_donors,
        'pending_requests': pending_requests,
        'total_blood_groups': blood_groups,
    }
    return render(request, 'donor/home.html', context)

def donor_list(request):
    blood_group = request.GET.get('blood_group', '')
    city = request.GET.get('city', '')
    
    donors = Donor.objects.filter(availability='Yes')
    
    if blood_group:
        donors = donors.filter(blood_group=blood_group)
    if city:
        donors = donors.filter(city__icontains=city)
    
    context = {
        'donors': donors,
        'selected_blood_group': blood_group,
        'selected_city': city,
    }
    return render(request, 'donor/donor_list.html', context)

def register_donor(request):
    if request.method == 'POST':
        donor_id = request.POST.get('donor_id')
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        contact_number = request.POST.get('contact_number')
        city = request.POST.get('city')
        blood_group = request.POST.get('blood_group')
        availability = request.POST.get('availability')
        
        # Check if donor already exists
        if Donor.objects.filter(donor_id=donor_id).exists():
            messages.error(request, 'Donor ID already exists.')
            return redirect('register_donor')
        
        if Donor.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect('register_donor')
        
        donor = Donor.objects.create(
            donor_id=donor_id,
            name=name,
            email=email,
            password=password,
            contact_number=contact_number,
            city=city,
            blood_group=blood_group,
            availability=availability,
            months_since_first_donation=0,
            number_of_donation=0,
            pints_donated=0,
            created_at='2024-01-01'
        )
        messages.success(request, 'Registration successful! You are now a registered donor.')
        return redirect('donor_list')
    
    return render(request, 'donor/register_donor.html')

def blood_request_list(request):
    blood_group = request.GET.get('blood_group', '')
    
    requests = BloodRequest.objects.filter(status='Pending')
    
    if blood_group:
        requests = requests.filter(blood_group=blood_group)
    
    context = {
        'requests': requests,
        'selected_blood_group': blood_group,
    }
    return render(request, 'donor/blood_request_list.html', context)

def create_blood_request(request):
    if request.method == 'POST':
        requester_name = request.POST.get('requester_name')
        requester_email = request.POST.get('requester_email')
        requester_contact = request.POST.get('requester_contact')
        hospital_name = request.POST.get('hospital_name')
        city = request.POST.get('city')
        blood_group = request.POST.get('blood_group')
        units_required = request.POST.get('units_required')
        urgency = request.POST.get('urgency')
        reason = request.POST.get('reason')
        
        blood_request = BloodRequest.objects.create(
            requester_name=requester_name,
            requester_email=requester_email,
            requester_contact=requester_contact,
            hospital_name=hospital_name,
            city=city,
            blood_group=blood_group,
            units_required=units_required,
            urgency=urgency,
            reason=reason,
            status='Pending'
        )
        messages.success(request, 'Blood request submitted successfully! Available donors will be able to contact you.')
        return redirect('blood_request_list')
    
    return render(request, 'donor/create_blood_request.html')
