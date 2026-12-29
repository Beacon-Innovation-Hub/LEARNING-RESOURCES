from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from rest_framework import mixins, viewsets
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .authentication import issue_token
from .models import Case
from .permissions import OwnerWritePermission, can_review
from .serializers import CaseSerializer
from .throttles import CasebookThrottle

@login_required
def portal(request):
    return render(request, "cases/portal.html")

class TokenView(APIView):
    # A logged-in browser session and CSRF-protected POST are required to mint a token.
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]
    throttle_classes = [CasebookThrottle]

    def post(self, request):
        return Response({"access_token": issue_token(request.user), "token_type": "Bearer", "expires_in": 300})

class CaseViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin,
                  mixins.CreateModelMixin, mixins.UpdateModelMixin, viewsets.GenericViewSet):
    queryset = Case.objects.all()
    serializer_class = CaseSerializer
    permission_classes = [IsAuthenticated, OwnerWritePermission]
    throttle_classes = [CasebookThrottle]

    def get_queryset(self):
        queryset = super().get_queryset()
        if can_review(self.request.user):
            return queryset
        return queryset.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
