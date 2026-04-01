from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

# 🔐 Admin Login View
def admin_login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)


def login_redirect(request):
    user = request.user

    if user.is_superuser:
        return redirect('/admin_dashboard/')

    elif user.groups.filter(name='Faculty').exists():
        return redirect('/faculty/dashboard/')

    else:
        return redirect('/students/dashboard/')

# 📊 Admin Dashboard
def admin_dashboard(request):
    if not request.user.is_authenticated or not request.user.is_superuser:
        return redirect('/admin_panel/')

    return render(request, 'admin_dashboard.html')