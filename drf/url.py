from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('proyecto_1/', include('proyecto_1.urls')),
    path('', include('proyecto_1.urls')),
]
