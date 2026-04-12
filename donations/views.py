from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Donation
from django.contrib import messages

def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('home')
        else:
            messages.error(request, "Registration failed. Please check the form data.")
    else:
        form = UserCreationForm()
    return render(request, 'donations/register.html', {'form': form})

def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'donations/login.html', {'form': form})

@login_required
def logout_user(request):
    logout(request)
    return redirect('home')

def home(request):
    donations = Donation.objects.filter(status='Available').order_by('-created_at')
    return render(request, 'donations/home.html', {'donations': donations})

@login_required
def donate(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        quantity = request.POST.get('quantity')
        pickup_location = request.POST.get('pickup_location')
        image = request.FILES.get('image')

        donation = Donation(
            donor=request.user,
            title=title,
            description=description,
            quantity=quantity,
            pickup_location=pickup_location,
            image=image
        )
        donation.save()
        messages.success(request, "Thank you! Your donation has been posted.")
        return redirect('home')

    return render(request, 'donations/donate.html')

@login_required
def claim_donation(request, donation_id):
    donation = get_object_or_404(Donation, id=donation_id)
    if donation.status == 'Available':
        donation.status = 'Claimed'
        donation.save()
        messages.success(request, f"You have claimed {donation.title}!")
    return redirect('home')
