# trips/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy, reverse

from .models import Trip # Импортируем модель Trip


# ----------------------------------------------------
# 1. View для регистрации нового пользователя
# ----------------------------------------------------
class SignUpView(CreateView):
    # Класс находится здесь, но вызывается через маршрут /accounts/signup/
    form_class = UserCreationForm
    success_url = reverse_lazy('login') 
    template_name = 'registration/signup.html'
    
# ----------------------------------------------------
# 2. View для создания нового путешествия (Create)
# ----------------------------------------------------
class TripCreateView(LoginRequiredMixin, CreateView):
    model = Trip
    template_name = 'trips/trip_create.html'
    # Поля, которые будут видны в форме
    fields = [
        'title', 
        'description', 
        'location_name', 
        'image', 
        'cost_total', 
        'safety_rating', 
        'is_public'
    ] 

    def form_valid(self, form):
        # Автоматически назначаем текущего пользователя автором
        form.instance.user = self.request.user 
        return super().form_valid(form)

    def get_success_url(self):
        # Перенаправляем на детальную страницу созданного поста
        return reverse('trips:trip_detail', kwargs={'pk': self.object.pk})

# ----------------------------------------------------
# 3. View для просмотра ленты (Read List)
# ----------------------------------------------------
class TripListView(ListView):
    model = Trip
    template_name = 'trips/trip_list.html'
    context_object_name = 'trips'
    ordering = ['-created_at'] # Сортировка от новых к старым

    def get_queryset(self):
        # Показываем все публичные путешествия ИЛИ
        # все путешествия, если пользователь - автор или админ.
        return Trip.objects.filter(is_public=True).order_by('-created_at')

# ----------------------------------------------------
# 4. View для детального просмотра (Read Detail)
# ----------------------------------------------------
class TripDetailView(DetailView):
    model = Trip
    template_name = 'trips/trip_detail.html'
    context_object_name = 'trip'

# ----------------------------------------------------
# 5. View для редактирования (Update)
# ----------------------------------------------------
class TripUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Trip
    template_name = 'trips/trip_update.html'
    # Используем те же поля, что и при создании
    fields = [
        'title', 
        'description', 
        'location_name', 
        'image', 
        'cost_total', 
        'safety_rating', 
        'is_public'
    ]
    
    def test_func(self):
        # Проверка: только автор может редактировать
        trip = self.get_object()
        return self.request.user == trip.user

# ----------------------------------------------------
# 6. View для удаления (Delete)
# ----------------------------------------------------
class TripDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Trip
    template_name = 'trips/trip_delete.html'
    success_url = reverse_lazy('trips:home') # Перенаправляем на главную после удаления
    
    def test_func(self):
        # Проверка: только автор может удалять
        trip = self.get_object()
        return self.request.user == trip.user