from django.urls import path
from .views import UserLoginView, RegisterView, logout_view, post_login_redirect

app_name = 'users'

urlpatterns = [
    path('', UserLoginView.as_view(), name='login'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', logout_view, name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
    path('redirect/', post_login_redirect, name='post_login_redirect'),
]