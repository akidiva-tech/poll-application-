from django.shortcuts import render

# Create your views here.
#creating first view 
from django.http import HttpResponse 

def index(request):
    return HttpResponse("Hello World, you're at poll index")