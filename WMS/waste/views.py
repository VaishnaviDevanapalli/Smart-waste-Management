from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Waste, CollectedWaste

#-------- auto create amin user-----
def create_admin_user():
    if not User.objects.filter(username="admin").exists():
        admin = User.objects.create_user(username="admin", password="admin123")
        admin.is_staff = True
        admin.is_superuser = True   
        admin.save()
create_admin_user()


# -------- ADMIN login with hardcoded credentials --------      

def admin_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            request.session['admin'] = True
            return redirect('admin_dashboard')

        return render(request, 'admin_login.html', {'error': 'Invalid credentials or not an admin'})

    return render(request, 'admin_login.html')


def admin_dashboard(request):
    if not request.session.get('admin'):
        return redirect('admin_login')

    wastes = Waste.objects.all()
    return render(request, 'admin_dashboard.html', {'wastes': wastes})

#------admin add waste ------
def admin_add_waste(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('admin_login')
    if request.method == 'POST':
        area_name = request.POST['area_name']
        waste_type = request.POST['waste_type']
        quantity = request.POST['quantity']

        Waste.objects.create(
            area_name=area_name,
            waste_type=waste_type,
            quantity=quantity
        )
        return redirect('admin_dashboard')
    return render(request, 'add_waste.html')



def mark_waste_collected(request, waste_id):
    if not request.session.get('admin'):
        return redirect('admin_login')

    waste = Waste.objects.get(id=waste_id)
    waste.status = "Collected"
    waste.save()
    return redirect('admin_dashboard')


def admin_logout(request):
    request.session.pop('admin', None)
    return redirect('admin_login')

#--------admin view all users----
def admin_view_users(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('admin_login')
    users= User.objects.all()
    return render(request, 'admin_users.html', {'users': users})


# -------- USER REGISTER --------
def user_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'user_register.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('user_login')

    return render(request, 'user_register.html')



# -------- USER LOGIN --------
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('user_dashboard')
        else:
            return render(request, 'user_login.html', {
                'error': 'Invalid credentials'
            })

    return render(request, 'user_login.html')



def user_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('user_login')

    wastes = Waste.objects.filter(status="Pending")
    return render(request, 'user_dashboard.html', {'wastes': wastes})


def collect_waste(request, waste_id):
    if not request.user.is_authenticated:
        return redirect('user_login')

    waste = Waste.objects.get(id=waste_id)
    waste.status = 'Collected'
    waste.save()

    return redirect('user_dashboard')

#----collect waste----
def collect_waste(request, waste_id):
    waste= get_object_or_404(Waste, id=waste_id)
    waste.status = 'Collected'
    waste.save()
    return redirect('user_dashboard')

#----view all users (admin)----
def view_users(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('admin_login')
    users= User.objects.filter(is_staff=False)
    return render(request, 'admin_users.html', {'users': users})

@login_required
def batch_page(request):
    return render(request, 'batch_page.html')

@login_required
def admin_users(request):
    users = User.objects.all()
    return render(request, 'admin_users.html', {'users': users})

def home(request):
    return render(request, 'home.html')

def user_logout(request):
    logout(request)
    return redirect('user_login')
