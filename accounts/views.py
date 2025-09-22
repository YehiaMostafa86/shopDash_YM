from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages


def auth(request):
    if request.method == 'POST':
        
        email = request.POST.get('email')
        password = request.POST.get('password')
        action = request.POST.get('action')
        if action == 'signup':
            username = request.POST.get('username').lower()        
            confirm_password = request.POST.get('confirm_password')
            if password == confirm_password:
                if (User.objects.filter(email=email,password=password).exists()):
                    
                    
                    return redirect('auth')
                else:
                    user_sign = User.objects.create(email=email,username=username,password=password)
                    user_sign.save()
                    request.session["my_user_id"] = user_sign.id
                    return redirect('profile',owner=username)
            else:
                return redirect('auth')
        elif action == 'login':
            if User.objects.filter(email=email,password=password).exists():
                user_login = User.objects.get(email=email,password=password)
                request.session["my_user_id"] = user_login.id
                
               
                return redirect('profile',owner=user_login.username)
            else:
                print("user doesnot exist")
                return redirect('auth')
              
    
                    
    return render(request, 'accounts/sign.html')

    
    
# Create your views here.
