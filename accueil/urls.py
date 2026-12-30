from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("accueil.urls")),
]

# Sur le PC seulement (DEBUG=True) : Django montre les médias.
# En production, c'est Nginx qui le fait.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)