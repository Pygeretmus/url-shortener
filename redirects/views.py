from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import RedirectRule
from .serializers import RedirectRuleSerializer


class RedirectRuleListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        rules = RedirectRule.objects.filter(owner=request.user)
        serializer = RedirectRuleSerializer(rules, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = RedirectRuleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(owner=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class RedirectRuleDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        return get_object_or_404(RedirectRule, pk=pk, owner=user)

    def get(self, request, pk):
        rule = self.get_object(pk, request.user)
        serializer = RedirectRuleSerializer(rule)
        return Response(serializer.data)

    def patch(self, request, pk):
        rule = self.get_object(pk, request.user)
        serializer = RedirectRuleSerializer(rule, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        rule = self.get_object(pk, request.user)
        rule.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class PublicRedirectView(APIView):
    permission_classes = []

    def get(self, request, redirect_identifier):
        rule = get_object_or_404(RedirectRule, redirect_identifier=redirect_identifier, is_private=False)
        return HttpResponseRedirect(rule.redirect_url)


class PrivateRedirectView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, redirect_identifier):
        rule = get_object_or_404(RedirectRule, redirect_identifier=redirect_identifier, is_private=True)
        return HttpResponseRedirect(rule.redirect_url)
