from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("TSM first Home page")j
def contact_page(request):
    return HttpResponse("This is our Contact info : 100")   
def lamps(request):
    return HttpResponse("here we see the lamps and desgines")
