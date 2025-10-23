# trips/urls.py

from django.urls import path
from . import views

app_name = 'trips'

urlpatterns = [
    # 1. ГЛАВНАЯ СТРАНИЦА / ЛЕНТА (Read)
    path('', views.TripListView.as_view(), name='home'), 
    
    # 2. РЕАЛИЗАЦИЯ ЗАПИСИ ПУТЕШЕСТВИЯ (Create)
    path('new/', views.TripCreateView.as_view(), name='trip_create'),
    
    # 3. ПРОСМОТР ДЕТАЛЕЙ (Read Detail)
    path('trip/<int:pk>/', views.TripDetailView.as_view(), name='trip_detail'),
    
    # 4. РЕДАКТИРОВАНИЕ/УДАЛЕНИЕ (Update/Delete)
    path('trip/<int:pk>/update/', views.TripUpdateView.as_view(), name='trip_update'),
    path('trip/<int:pk>/delete/', views.TripDeleteView.as_view(), name='trip_delete'),
]