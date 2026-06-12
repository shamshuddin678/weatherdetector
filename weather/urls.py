from django.contrib import admin
from django.urls import path

#  way 1 from weather import views or down way 2 
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index,name="index")
]
