"""
URL configuration for PortalNoticias project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from django.contrib import admin
from django.urls import path, include
from . import views

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('noticias.urls')),
    #path('', views.index, name='path_index'),
    path('Nosotros', views.nosotros, name='nosotros'),
    path('Usuarios/',include('usuarios.urls')),
    path('Comentarios/',include('comentarios.urls')),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
