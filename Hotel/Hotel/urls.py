"""
URL configuration for Hotel project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Htlapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Homes,name='home'),
    path('login/',views.login_user,name='login'),
    path('register/',views.register_user,name='register'),
    path('logout/',views.logout_user,name='logout'),
    path('profile/',views.profile,name='profile'),
    path('room/',views.Rooms,name='room'),
    path('rooms/',views.Rom,name='rooms'),
    path('about/',views.About,name='about'),
    path('contact/',views.Contact,name='contact'),
    path("rooms/deluxe/", views.deluxe_rooms, name="deluxe"),
    path("rooms/executive/", views.executive_rooms, name="executive"),
    path("rooms/family/", views.family_rooms, name="family"),
    path('room/<int:room_id>/', views.room_details, name='room_details'),
]
