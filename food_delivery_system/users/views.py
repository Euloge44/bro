from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views import View

from .forms import RegistrationForm, LoginForm
from .models import CustomUser, UserRole


def is_adminpanel(user: CustomUser) -> bool:
    return user.is_staff or user.role == UserRole.ADMIN


class UserLoginView(LoginView):
    template_name = 'users/login.html'
    authentication_form = LoginForm


class RegisterView(View):
    def get(self, request):
        form = RegistrationForm()
        return render(request, 'users/register.html', {'form': form})

    def post(self, request):
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            if user.role == UserRole.ADMIN:
                # Regular users cannot self-assign admin; restrict permissions
                user.is_staff = True
                user.save()
            login(request, user)
            return redirect('users:post_login_redirect')
        return render(request, 'users/register.html', {'form': form})


@login_required
def post_login_redirect(request):
    user: CustomUser = request.user
    if user.role == UserRole.CLIENT:
        return redirect('client:dashboard')
    if user.role == UserRole.RESTAURANT:
        return redirect('restaurant:dashboard')
    if user.role == UserRole.LIVREUR:
        return redirect('livreur:dashboard')
    if is_adminpanel(user):
        return redirect('adminpanel:dashboard')
    return redirect('users:login')


@login_required
def logout_view(request):
    logout(request)
    return redirect('users:login')


@login_required
def dashboard_router(request):
    return post_login_redirect(request)
