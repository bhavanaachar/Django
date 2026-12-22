from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def t1(request):
    return render(request,'t1.html')

def t2(request):
    return render(request,'t2.html')


'''
base_app view
t2=> t2.html

app1
a1=>a1.html
a2-> a2.html

'''