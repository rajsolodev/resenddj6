from django.urls import path
from app import views

urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("simple-email/", views.SimpleEmailView.as_view(), name="simple_email"),
    path("html-email/", views.HtmlEmailView.as_view(), name="html_email"),
    path("attachment-email/", views.AttachmentEmailView.as_view(), name="attachment_email"),
    path("advanced-email/", views.AdvancedEmailView.as_view(), name="advanced_email"),
]
