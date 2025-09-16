from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('logistic.urls')),
    path('', include('regression.urls')),
    path('admin/', admin.site.urls),
]