
from django.shortcuts import render, redirect
from django.contrib.auth import login

from .forms import PatientRegistrationForm
from .models import Patient


def home(request):
    return render(request, 'accounts/home.html')


def register(request):

    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            Patient.objects.create(
                user=user,
                phone=form.cleaned_data['phone']
            )

            login(request, user)

            return redirect('home')

    else:
        form = PatientRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )
