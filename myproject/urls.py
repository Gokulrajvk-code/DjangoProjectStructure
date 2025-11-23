"""
URL configuration for myproject project.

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
from app1 import views as view1

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',view1.index,name='index'),
    path('about',view1.about,name='about'),
    path('contact',view1.contact,name='contact'),
    path('services',view1.services,name='services'),
    path('home',view1.home,name='home'),
    path('info',view1.info,name='info'),
    path('help',view1.help,name='help'),
    path('faq',view1.faq,name='faq'),
    path('profile',view1.profile,name='profile'),
    path('settings',view1.settings,name='settings'),
    path('dashboard',view1.dashboard,name='dashboard'),
    path('reports',view1.reports,name='reports'),
    

]
