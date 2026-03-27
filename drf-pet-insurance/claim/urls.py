from django.urls import path
from .views import (
    CreateClaimView,
    ClaimListView,
    ClaimDetailView,
    ReviewClaimView,
    ApproveClaimView,
    RejectClaimView
)

urlpatterns = [
    path('claims/', ClaimListView.as_view()),
    path('claims/create/', CreateClaimView.as_view()),
    path('claims/<int:pk>/', ClaimDetailView.as_view()),
    path('claims/<int:pk>/review/', ReviewClaimView.as_view()),
    path('claims/<int:pk>/approve/', ApproveClaimView.as_view()),
    path('claims/<int:pk>/reject/', RejectClaimView.as_view()),
]