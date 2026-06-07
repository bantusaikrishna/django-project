from django.shortcuts import render

def home(request):
    return render(request, 'documents/home.html')


def provider_documents(request):
    return render(request, 'documents/provider_documents.html')


def license_details(request):
    return render(request, 'documents/license_details.html')


def study_certificate(request):
    return render(request, 'documents/study_certificate.html')