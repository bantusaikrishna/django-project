from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('provider-documents/',
         views.provider_documents,
         name='provider_documents'),

    path('license/',
         views.license_details,
         name='license'),

    path('study-certificate/',
         views.study_certificate,
         name='study_certificate'),
]