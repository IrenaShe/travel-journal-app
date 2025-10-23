# journal/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings  
from django.conf.urls.static import static 
from trips.views import SignUpView 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # 1. МАРШРУТЫ АУТЕНТИФИКАЦИИ
    # Включает встроенные URL-адреса, но теперь мы добавим SignUpView
    path('accounts/', include('django.contrib.auth.urls')), 
    
    # ДОБАВЬТЕ ЭТУ СТРОКУ, чтобы /accounts/signup/ заработал
    path('accounts/signup/', SignUpView.as_view(), name='signup'),
    
    # 2. МАРШРУТЫ НАШЕГО ПРИЛОЖЕНИЯ (для главной страницы)
    path('', include('trips.urls')),       
]

# ДОБАВИТЬ: Обслуживание медиа-файлов
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
