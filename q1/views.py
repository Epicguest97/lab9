from django.shortcuts import render
from .forms import RegistrationForm

# Create your views here.

def register(request):
    form = RegistrationForm()
    return render(request, 'q1/register.html', {'form': form})

def success(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            contact = form.cleaned_data['contact']
            context = {
                'username': username,
                'email': email,
                'contact': contact,
            }
            return render(request, 'q1/success.html', context)
    return render(request, 'q1/register.html', {'form': RegistrationForm()})
