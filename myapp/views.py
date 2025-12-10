from django.shortcuts import render

from django.http import HttpResponse

# Simple text response
def hello(request):
    return HttpResponse("Hello, Django is working!")

# Or render a template
def home(request):
    return render(request, "home.html", {"name": "Andre"})
