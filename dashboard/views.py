from django.shortcuts import render

def home(request):
    return render(request, 'home.html', {"full_name": "YOUR FULL NAME"})

def about (request):
    return render(request, 'about.html')

# Create your views here.
