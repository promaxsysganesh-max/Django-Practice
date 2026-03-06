from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request,'index.html')
#     return HttpResponse("Hello world! this is Home Page")
    

def about(request):
    return HttpResponse("Hello world! this is About Page")

def contact(request):
    return HttpResponse("Hello world! this is Contact Page")