from django.contrib import admin
from django.urls import path
from apps.base import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.homepage_view, name='homepage'),
    path('base/', views.base_view, name='base'),
    path('urmat/', views.urmat_view, name='urmat'),
    path('sierra/', views.sierra_view, name='sierra'),
]
