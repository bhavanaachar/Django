from django.shortcuts import render

# Create your views here.
def app2(request,inp):
    if inp.lower()=='a1':
        return render(request,'a1.html')
    if inp.lower()=='a2':
        return render(request,'a2.html')
    else:
        return render(request,'a1.html')

