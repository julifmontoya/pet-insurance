from rest_framework.generics import ListCreateAPIView, ListAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Pet
from .serializers import PetSerializer


class PetListCreateView(ListCreateAPIView):
    serializer_class = PetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pet.objects.filter(owner=self.request.user)


class PetListView(ListAPIView):
    serializer_class = PetSerializer
    permission_classes = (AllowAny,)

    def get_queryset(self):
        return Pet.objects.all()

    
class PetDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = PetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pet.objects.filter(owner=self.request.user)