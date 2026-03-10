from django.shortcuts import render


# Create your views here.
def index(request):
    return render(request, 'main/index.html')

def about(request):
    return render(request, 'main/about.html')

def help_page(request):
    return render(request, 'main/help.html')