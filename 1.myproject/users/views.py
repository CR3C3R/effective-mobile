from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model, login, logout, update_session_auth_hash, authenticate
from django.contrib import messages
import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
print("BASE_DIR:", BASE_DIR)
print("Templates dir exists:", (BASE_DIR / "templates").exists())
print("Files in templates:", os.listdir(BASE_DIR / "templates"))

User = get_user_model()

# Регистрация
def register_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if not all([first_name, email, password, password2]):
            messages.error(request, "Заполните все поля")
            return redirect('register')
        if password != password2:
            messages.error(request, "Пароли не совпадают")
            return redirect('register')
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email уже зарегистрирован")
            return redirect('register')

        user = User.objects.create_user(
            username=email,  # email как username
            first_name=first_name,
            email=email,
            password=password
        )
        login(request, user)
        messages.success(request, "Регистрация успешна")
        return redirect('profile')

    return render(request, 'register.html')


# Логин
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user:
            if not user.is_active:
                messages.error(request, "Аккаунт деактивирован")
                return redirect('login')
            login(request, user)
            messages.success(request, f"Вы вошли как {user.first_name}")
            return redirect('profile')
        messages.error(request, "Неверный email или пароль")
        return redirect('login')
    return render(request, 'login.html')


# Logout
def logout_view(request):
    logout(request)
    messages.success(request, "Вы вышли из системы")
    return redirect('login')


# Профиль
def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST' and 'update_profile' in request.POST:
        first_name = request.POST.get('first_name')
        email = request.POST.get('email')
        if not all([first_name, email]):
            messages.error(request, "Заполните все поля")
            return redirect('profile')
        if User.objects.filter(email=email).exclude(pk=request.user.pk).exists():
            messages.error(request, "Этот email уже занят")
            return redirect('profile')
        request.user.first_name = first_name
        request.user.email = email
        request.user.username = email
        request.user.save()
        messages.success(request, "Профиль обновлён")
        return redirect('profile')

    return render(request, 'profile.html')


# Смена пароля
def change_password_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    if request.method == 'POST':
        old = request.POST.get('old_password')
        new = request.POST.get('new_password')
        new2 = request.POST.get('new_password2')
        if not all([old, new, new2]):
            messages.error(request, "Заполните все поля")
            return redirect('profile')
        if not request.user.check_password(old):
            messages.error(request, "Старый пароль неверен")
            return redirect('profile')
        if new != new2:
            messages.error(request, "Новые пароли не совпадают")
            return redirect('profile')
        request.user.set_password(new)
        request.user.save()
        update_session_auth_hash(request, request.user)
        messages.success(request, "Пароль изменён")
        return redirect('profile')
    return redirect('profile')


# Мягкое удаление
def soft_delete_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    request.user.soft_delete()
    logout(request)
    messages.success(request, "Аккаунт деактивирован")
    return redirect('login')
