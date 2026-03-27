from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from .models import Claim
from .serializers import ClaimSerializer
from user.permissions import IsCustomer, IsSupport
import threading
from django.conf import settings
from .services import ClaimProcessor


class CreateClaimView(CreateAPIView):
    serializer_class = ClaimSerializer
    permission_classes = [IsAuthenticated, IsCustomer]

    def perform_create(self, serializer):
        claim = serializer.save()

        if getattr(settings, "TESTING", False):
            # ✅ run synchronously in tests
            ClaimProcessor.process_claim(claim.id)
        else:
            thread = threading.Thread(
                target=ClaimProcessor.process_claim,
                args=(claim.id,)
            )
            thread.start()


class ClaimListView(ListAPIView):
    serializer_class = ClaimSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role == 'ADMIN':
            return Claim.objects.all()

        return Claim.objects.filter(owner=user)


class ClaimDetailView(RetrieveAPIView):
    queryset = Claim.objects.all()
    serializer_class = ClaimSerializer
    permission_classes = [IsAuthenticated]


class ReviewClaimView(APIView):
    permission_classes = [IsAuthenticated, IsSupport]

    def patch(self, request, pk):
        claim = Claim.objects.get(pk=pk)
        claim.status = 'IN_REVIEW'
        claim.save()

        return Response({"message": "Claim moved to IN_REVIEW"})


class ApproveClaimView(APIView):
    permission_classes = [IsAuthenticated, IsSupport]

    def patch(self, request, pk):
        claim = Claim.objects.get(pk=pk)
        claim.status = 'APPROVED'
        claim.save()

        return Response({"message": "Claim approved"})


class RejectClaimView(APIView):
    permission_classes = [IsAuthenticated, IsSupport]

    def patch(self, request, pk):
        claim = Claim.objects.get(pk=pk)
        claim.status = 'REJECTED'
        claim.review_notes = request.data.get("review_notes")
        claim.save()

        return Response({"message": "Claim rejected"})
