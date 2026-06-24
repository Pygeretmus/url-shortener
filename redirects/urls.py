from django.urls import path

from .views import RedirectRuleDetailView, RedirectRuleListCreateView

urlpatterns = [
    path('url/', RedirectRuleListCreateView.as_view(), name='redirect-rule-list'),
    path('url/<uuid:pk>/', RedirectRuleDetailView.as_view(), name='redirect-rule-detail'),
]
