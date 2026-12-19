"""
URL configuration for smarthaven project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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


from .views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('userregistration',userregistrationapi.as_view(),name='userregistration'),
    path('userlogin',userloginapi.as_view(),name='userlogin'),
    path('userprofile/<int:login_id>',userprofileapi.as_view(),name='managefriend'),
    path('managefriend/<int:login_id>',managefriendapi.as_view(),name='managefriend'),
    path('managefriends/<int:login_id>',managefriendapi.as_view(),name='managefriends'),
    path('managefriends/<int:login_id>/<int:friend_id>', managefriendapi.as_view()),
]
