from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password,check_password
from .models import Logins_Form

def register_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("mail")
        phone = request.POST.get("phone")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("register")

        if Logins_Form.objects.filter(name=username).exists():
            messages.error(request, "Username already taken!")
            return redirect("register")

        if Logins_Form.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("register")

        # ✅ Save encrypted password
        Logins_Form.objects.create(
            name=username,
            email=email,
            phone=phone,
            password=make_password(password)
        )
        
        messages.success(request, "Account created successfully!")
        return redirect("login")

    return render(request, "testapp/register.html")


def login_user(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = Logins_Form.objects.filter(email=email).first()
        if user and check_password(password, user.password):
            request.session['user_id'] = user.id
            request.session['user_name'] = user.name
            request.session['email'] = user.email
            messages.success(request, "Login successful!")
            return redirect("home")
        else:
            messages.error(request, "Invalid email or password!")
            return redirect("login")

    return render(request, "testapp/login.html")


def logout_user(request):
    request.session.flush()
    messages.success(request, "Logged out successfully.")
    return redirect("home")


def Homes(req):
    return render(req,'testapp/index.html')
def Login(req):
    return render(req,'testapp/login.html')
def Register(req):
    return render(req,'testapp/register.html')
def Rooms(req):
    return render(req,'testapp/rooms.html')
def Rom(req):
    return render(req,'testapp/room.html')

def About(request):
    if 'user_id' not in request.session:
        return redirect('login')
    return render(request, 'testapp/about.html')

def Contact(request):
    if 'user_id' not in request.session:
        return redirect('login')
    return render(request, 'testapp/contact.html')

def family(request):
    return render(request, "testapp/family.html")

def profile(request):
    # us=Logins_Form.objects.filter(email=email)
    # print(us)
    return render(request,'testapp/profile.html')

from .models import Room
def deluxe_rooms(request):
    rooms = Room.objects.filter(room_type="Deluxe")
    print(rooms)
    return render(request, "testapp/deluxe.html", {"rooms": rooms})
def executive_rooms(request):
    rooms = Room.objects.filter(room_type="Executive")
    print(rooms)
    return render(request, "testapp/executive.html", {"rooms": rooms})
def family_rooms(request):
    rooms = Room.objects.filter(room_type="Family")
    return render(request, "testapp/family.html", {"rooms": rooms})

from django.shortcuts import get_object_or_404
from .models import Room
def room_details(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    return render(request, 'testapp/room_details.html', {'room': room})