from django.contrib import admin
from django.urls import path
from djangoBasic.views import hello

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', hello),  # This routes any request to /hello
]