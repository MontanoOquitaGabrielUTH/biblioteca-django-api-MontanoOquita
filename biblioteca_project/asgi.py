import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from channels.security.websocket import AllowedHostsOriginValidator

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'biblioteca_project.settings')

django_asgi_app = get_asgi_application()

from libros.routing import websocket_urlpatterns

# Prueba esto para ver si conecta
application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AuthMiddlewareStack(  # Quitamos el AllowedHostsOriginValidator por ahora
        URLRouter(websocket_urlpatterns)
    ),
})