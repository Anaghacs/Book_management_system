"""
URL configuration for book_management_system_project project.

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
from django.urls import include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('book_management_app.urls')),  

    # Role-based apps
    path('user/', include(('user_app.urls', 'user_app'), namespace='user_app')),
    path('superadmin/', include(('admin_app.urls', 'admin_app'), namespace='admin_app')), 
    path('librarian/', include('librarian_app.urls', namespace='librarian_app')),
]
