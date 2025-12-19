
from django.urls import path, include
from users.views import email, login, profile, register, logout
app_name = "users"
urlpatterns = [  
    path('email/', email, name='email'),
    path('login/', login,  name='login'),
    path('profile/', profile,  name='profile'),
    path('register/', register,  name='register'),  
    path('logout/', logout,  name='logout'),
 ]
