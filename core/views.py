from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.

def index(request):
    return render(request, 'core/index.html')

def servicios(request):
    return render(request, 'core/servicios.html')

def contacto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        mensaje = request.POST.get('mensaje')

        # Enviar email
        send_mail(
            subject=f"Mensaje de {nombre}",
            message=mensaje,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=['juancruziunnisi98@gmail.com'],
        )
        return render(request, 'core/contacto.html', {'enviado': True})

    return render(request, 'core/contacto.html')