from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import  path

from .views import page_accueil, page_sante

urlpatterns = [

    path("",  page_accueil),
    path("sante/",  page_sante),
]


