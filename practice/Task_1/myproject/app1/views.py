from django.shortcuts import render

# Create your views here.
def app1(request,inp='none'):
    if inp.lower()=='default':
        return render(request,'default.html')
    if inp.lower()=='t1':
        return render(request,'t1.html')
    else:
        return render(request,'default.html')
