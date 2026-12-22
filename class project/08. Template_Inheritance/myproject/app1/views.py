from django.shortcuts import render

# Create your views here.

def a1(request):
    return render(request,'a1.html')

def a2(request):
    return render(request,'a2.html')