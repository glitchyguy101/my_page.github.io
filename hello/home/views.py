from django.shortcuts import render, HttpResponse, redirect
from django.templatetags.static import static
from home.models import Contact, User
from datetime import datetime
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from home.math import square_area
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required
def home(request):  
    #return render(request, "index.html")
    return HttpResponse("Hello, World! This is the home page.")

def index(request):  
    context = {
        "name": "John Doe"
    }
    return render(request, "index.html")

@login_required
def home(request):  
    messages.success(request, "Welcome to the Home Page!")
    return render(request, "home.html")

def about(request):  
    return render(request, "about.html")

def contact(request):  
    if request.method == "POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        contact = Contact(name=name, phone=phone, email=email, subject=subject, message=message, date = datetime.today())
        contact.save()    
    return render(request, "contact.html")
def services(request):  
    return render(request, "services.html")

def user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        print(f"Username: {username}")
        email = request.POST.get('email')
        print(f"Email: {email}")
        password = request.POST.get('password')
        print(f"Password: {password}")
        is_active = request.POST.get('is_active', 'off') == 'on'
        print(f"Is Active: {is_active}")
        #user = User(username=username, email=email, password=password, is_active=is_active, date = datetime.today())
        #user.save()
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            print("User authenticated successfully.")
            return redirect('home')
        #messages.success(request, "User created successfully!")
        else:
            pass#messages.success(request, "Thers an error in loging-in, try again..")
    return render(request, 'user.html')  # nothing passed on GET

def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('user')

'''from django.shortcuts import render

def nomura(request):
    hero_items = [
        {'img': static('img/pexels.jpg'), 'title': "Global Economy", 'sub': "What's on the horizon?"},
        {'img': static('img/ml2.webp'), 'title': "Sustainable Finance", 'sub': "Our latest initiatives"},
    ]

    feature_cards = [
        {'img': static('img/ml1.webp'), 'title': "Nomura Connects", 'desc': "Connecting markets east and west.", 'link': '#'},
        {'img': static('img/ml3.webp'), 'title': "Investor Relations", 'desc': "Latest financials & reports.", 'link': '#'},
        {'img': static('img/Nature landscape.jpeg'), 'title': "Innovation", 'desc': "New ideas in finance.", 'link': '#'},
    ]

    return render(request, 'nomura_home.html', {'hero_items': hero_items,'feature_cards': feature_cards})
'''
