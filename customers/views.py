from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as authlogin, logout as authlogout
from django.contrib import messages
from .models import Customer


# Create your views here.
def signup(request):
    if request.POST and 'register'in request.POST:
        try:
            username=request.POST.get('username')
            email=request.POST.get('email')
            password=request.POST.get('password')
            address=request.POST.get('address')
            phone=request.POST.get('phone')

            user=User.objects.create_user(username=username,email=email,password=password)

            Customer.objects.create(user=user,address=address,phone=phone,name= username)

            messages.success(request,"Account created successfully. Please login to continue.")
            return redirect('account')

        except Exception:
            messages.error(request,"Duplicate username or email. Please choose a different one.")
            return render(request, 'account.html', {'show_register': True})

    return render(request, 'account.html')


def login(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(username=username,password=password)

        if user is not None:
            authlogin(request,user)
            return redirect('home')
        else:
            messages.error(request,"Invalid username or password. Please try again.")
            return render(request,'account.html',{'show_register': False})
    return render(request, 'account.html')


def logout(request):
    authlogout(request)  
    return redirect('home')
