from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .views import home_view, register_view, history_view

urlpatterns = [path('', home_view, name='home'),
               path('register/', register_view, name='register'),
               path('login/', LoginView.as_view(template_name='weather/login.html'), name='login'),
               path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
               path('history/', history_view, name='history'),
               ]

