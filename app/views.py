from django.views.generic import TemplateView
from django.views import View
from django.http import JsonResponse
from django.conf import settings
from django.core.mail import send_mail, EmailMessage
from django.template.loader import render_to_string

class IndexView(TemplateView):
    template_name = "app/index.html"

# SIMPLE EMAIL
class SimpleEmailView(View):
    def get(self, request):
        send_mail(
            subject="Simple Email via Resend",
            message="This is a simple text email",
            from_email=settings.FROM_EMAIL,
            recipient_list=[settings.TEST_RECIPIENT],
            # html_message="<strong>This is an optional HTML part.</strong>",
        )
        return JsonResponse({
            "success": True,
            "message": "Simple email sent successfully"
        })
    
# HTML EMAIL
class HtmlEmailView(View):
    def get(self, request):
        email = EmailMessage(
            subject="HTML EMail via Resend",
            body="<h2 style='color: green;'>Hello!</h2><p>This is a styled HTML email.</p>",
            from_email=settings.FROM_EMAIL,
            to=[settings.TEST_RECIPIENT],
        )
        email.content_subtype = "html"
        email.send()
        return JsonResponse({
            "success": True,
            "message": "HTML email sent successfully"
        })
    
# EMAIL WITH ATTACHMENT
class AttachmentEmailView(View):
    def get(self, request):
        pdf_path = settings.BASE_DIR / "sample.pdf" 
        email = EmailMessage(
            subject="Attachment email via resend",
            body="Please find the attached PDF",
            from_email=settings.FROM_EMAIL,
            to=[settings.TEST_RECIPIENT],
        )
        email.attach_file(pdf_path)
        email.send()
        return JsonResponse({
            "success": True,
            "message": "Email with attachment sent successfully"
        })
  
# ADVANCED TEMPLATE EMAIL
class AdvancedEmailView(View):
    def get(self , request):
        html_content = render_to_string("app/welcome.html", {
            "user_name": "Django Developer",
            "user_email": settings.TEST_RECIPIENT,
            "dashboard_url": "THIS IS DASHBOARD URL",
        })
        email = EmailMessage(
            subject="Advance Template EMail via Resend",
            body=html_content,
            from_email=settings.FROM_EMAIL,
            to=[settings.TEST_RECIPIENT],
        )
        email.content_subtype = "html"
        email.send()
        return JsonResponse({
            "success": True,
            "message": "Advanced template email sent successfully"
        })