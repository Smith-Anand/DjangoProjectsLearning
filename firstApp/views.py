from django.http import HttpResponse
from django.shortcuts import render

def aboutUs(request):
    return HttpResponse("Hello smith")
def product(request, id):
    return HttpResponse(f"Product ID is {id}")
def home(request):
    return render(request,"home.html")