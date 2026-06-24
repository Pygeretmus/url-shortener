from django.urls import path

from .views import PrivateRedirectView, PublicRedirectView, RedirectRuleDetailView, RedirectRuleListCreateView

urlpatterns = [
    path('url/', RedirectRuleListCreateView.as_view(), name='redirect-rule-list'),
    path('url/<uuid:pk>/', RedirectRuleDetailView.as_view(), name='redirect-rule-detail'),
    path('redirect/public/<str:redirect_identifier>/', PublicRedirectView.as_view(), name='redirect-public'),
    path('redirect/private/<str:redirect_identifier>/', PrivateRedirectView.as_view(), name='redirect-private'),
]
