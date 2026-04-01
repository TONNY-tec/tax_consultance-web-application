from django.shortcuts import render, redirect
from django.shortcuts import render, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from .models import Consultation, Career, Resource
from .forms import ConsultationForm, CareerForm, ResourceForm
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from .sms_service import send_live_sms


# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html') 

from django.shortcuts import render
from .models import Career, Resource # Ensure these models are imported

def careers(request):
    # Fetch only active careers, ordered by the most recent post
    active_careers = Career.objects.filter(is_active=True).order_by('-posted_on')
    
    context = {
        'careers': active_careers
    }
    return render(request, 'careers.html', context)

def resources(request):
    # Fetch all resources, ordered by the most recent upload
    all_resources = Resource.objects.all().order_by('-created_at')
    
    context = {
        'resources': all_resources
    }
    return render(request, 'resources.html', context)
def terms_and_conditions(request):
    return render(request, 'terms.html')

# def book_consultation(request):
#     if request.method == 'POST':
#         form = ConsultationForm(request.POST)
#         if form.is_valid():
#             # 1. Save the data to the database
#             consultation = form.save() 

#             # Now 'consultation' exists, and we can access .full_name
#             return redirect('booking_success', name=consultation.full_name)        
#     else:
#         form = ConsultationForm()
    
#     return render(request, 'book_consultation.html', {'form': form})


# application/views.py


# --- DEVELOPMENT SMS MOCK FUNCTION ---
def send_dev_sms(phone, message):
    print("\n" + "-"*30)
    print(f"DEBUG SMS SENT TO: {phone}")
    print(f"MESSAGE: {message}")
    print("-"*30 + "\n")


def book_consultation(request):
    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        if form.is_valid():
            consultation = form.save() 

            # 1. Email Logic
            subject = f"Consultation Confirmed: {consultation.service} - HS Consulting"
            message = (
                f"Dear {consultation.full_name},\n\n"
                f"We have received your booking for '{consultation.service}'. "
                f"Our team will reach out shortly.\n\n"
                f"Regards, HS Consulting Team"
            )
            try:
                send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [consultation.email])
            except Exception as e:
                print(f"Email Error: {e}")

            # 2. REAL SMS Logic
            sms_text = (
                f"Hello {consultation.full_name}, HS Consulting has received your "
                f"booking for {consultation.service}. We will contact you shortly."
            )
            # This now sends a real SMS to the client's phone
            send_live_sms(consultation.phone_number, sms_text)

            return redirect('booking_success', name=consultation.full_name)        
    else:
        form = ConsultationForm()
    return render(request, 'book_consultation.html', {'form': form})


def booking_success(request, name):
    return render(request, 'booking_success.html', {'name': name})

#job application view
def apply_career(request, job_id):
    # Fetch the specific job or return a 404 error if not found
    job = get_object_or_404(Career, id=job_id, is_active=True)
    
    context = {
        'job': job,
        'hr_email': 'hr@hsconsulting.co.ke' # Define your HR email here
    }
    return render(request, 'apply_detail.html', context)


#admin views

@user_passes_test(lambda u: u.is_staff) # Only admins can see this
def admin_dashboard(request):
    context = {
        'total_bookings': Consultation.objects.count(),
        'recent_bookings': Consultation.objects.order_by('-created_at')[:5],
        'active_careers': Career.objects.filter(is_active=True).count(),
        'total_resources': Resource.objects.count(),
    }
    return render(request, 'admin.html', context)


def career_list(request):
    # Only show careers marked as 'is_active' in the admin
    active_jobs = Career.objects.filter(is_active=True).order_by('-posted_on')
    return render(request, 'careers.html', {'careers': active_jobs})

def resource_hub(request):
    # Fetch all uploaded resources to show on the website
    all_resources = Resource.objects.all().order_by('-created_at')
    return render(request, 'resources.html', {'resources': all_resources})
    
@user_passes_test(lambda u: u.is_staff)
def add_career(request):
    if request.method == 'POST':
        # 1. Bind the form with POST data
        form = CareerForm(request.POST)
        
        # 2. Validate and Save
        if form.is_valid():
            form.save()
            # 3. Redirect back to our custom admin dashboard
            return redirect('admin_dashboard')
    else:
        form = CareerForm()
    
    return render(request, 'add_career.html', {'form': form})

@user_passes_test(lambda u: u.is_staff)
def add_resource(request):
    if request.method == 'POST':
        # request.FILES is mandatory for file uploads!
        form = ResourceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = ResourceForm()
    return render(request, 'add_resource.html', {'form': form})


@user_passes_test(lambda u: u.is_staff)
def consultation_detail(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)
    return render(request, 'consultation_detail.html', {'consultation': consultation})

# Delete a consultation
@user_passes_test(lambda u: u.is_staff)
def delete_consultation(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)
    if request.method == 'POST':
        consultation.delete()
        return redirect('admin_dashboard')
    return render(request, 'consultation_confirm_delete.html', {'consultation': consultation})

@user_passes_test(lambda u: u.is_staff)
def toggle_consultation_status(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)
    consultation.is_handled = not consultation.is_handled
    
    if consultation.is_handled:
        consultation.handled_at = timezone.now()
        
        # 1. Handled Email
        subject = "Update: Your Consultation with HS Consulting"
        email_message = f"Dear {consultation.full_name}, your inquiry regarding {consultation.service} has been processed."
        try:
            send_mail(subject, email_message, settings.DEFAULT_FROM_EMAIL, [consultation.email])
        except Exception as e:
            print(f"Handled Email Error: {e}")

        # 2. REAL SMS Logic
        sms_text = (
            f"Hello {consultation.full_name}, your request regarding "
            f"{consultation.service} has been reviewed by HS Consulting. "
            f"Check your email for the next steps."
        )
        # This sends a real notification when marked as handled
        send_live_sms(consultation.phone_number, sms_text)

    else:
        consultation.handled_at = None
        
    consultation.save()
    return redirect('admin_dashboard')