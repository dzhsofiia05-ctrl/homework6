from django.shortcuts import render
from .models import myInfo
# Create your views here.
def base(request):
    return render(request,'base.html')

def base_view(request):
    info = myInfo.objects.first()
    return render(request,'base_view.html',{'info':info})

def homepage_view(request):
    return render(request,'homepage.html')

def urmat_view(request):
    return render(request,'urmat.html')

def sierra_view(request):
    return render(request, 'sierra.html')



