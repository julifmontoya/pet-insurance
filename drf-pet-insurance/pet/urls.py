from django.urls import path
from .views import PetListCreateView, PetListView, PetDetailView

urlpatterns = [
    path('pets/', PetListView.as_view()),
    path('pets/create/', PetListCreateView.as_view()),
    path('pets/<uuid:pk>/', PetDetailView.as_view()),
]