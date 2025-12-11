from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

def trimite_email_confirmare(user):
    context = {
        "first_name": user.first_name,
        "last_name": user.last_name,
        "username": user.username,
        "cod": user.cod,
    }

    html_content = render_to_string("email_confirmare.html", context)

    email = EmailMultiAlternatives(
        subject="Confirmă emailul - Project Sumatra",
        body="Te rugăm să confirmi emailul folosind un client care suportă HTML.",
        from_email="projectsumatra9@gmail.com",
        to=[user.email],
    )

    email.attach_alternative(html_content, "text/html")
    email.send()