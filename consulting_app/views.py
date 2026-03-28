from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ConsultationForm

# Create your views here.
def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html') 

def careers(request):
    return render(request, 'careers.html')

def resources(request):
    return render(request, 'resources.html')

def terms_and_conditions(request):
    return render(request, 'terms.html')

def book_consultation(request):
    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        if form.is_valid():
            # Save the data to the database
            form.save()
            
            # Add a success message for the user
            messages.success(request, 'Thank you! Your consultation request has been received. A tax expert will contact you shortly.')
            
            # Redirect back to the same page to clear the form and show the message
            return redirect('book_consultation')
        else:
            messages.error(request, 'There was an error in your submission. Please check the fields below.')
    else:
        # Provide a blank form for GET requests
        form = ConsultationForm()
    
    context = {
        'form': form,
        'company_name': 'HS Consulting',
    }
    return render(request, 'book_consultation.html', context)