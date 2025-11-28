from django.contrib import admin
from django.urls import path
from catalog.views import book_detail 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', book_detail, name='home'), 
]