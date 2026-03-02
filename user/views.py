from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import CustomUserCreationForm


def registeruser(request):
    form = CustomUserCreationForm()

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(request, "🎉 Account created successfully!")
            return redirect('home')
        else:
            messages.error(request, "❌ Registration failed. Please fix the errors below.")

    return render(request, 'user/login.html', {
        'form': form,
        'page': 'register'
    })


def loginuser(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request, "✅ Logged in successfully!")
            return redirect('home')
        else:
            messages.error(request, "❌ Invalid username or password")

    return render(request, 'user/login.html', {
        'page': 'login'
    })


def logoutuser(request):
    logout(request)
    messages.success(request, "👋 You have been logged out successfully!")
    return redirect('login')
