from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
<<<<<<< HEAD
    path('login/', views.ProfessionalLoginView.as_view(), name='login'),
=======
    path('login/', auth_views.LoginView.as_view(), name='login'),
>>>>>>> 8167baef205523defe709f44fa8bbba86bfeada3
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
]