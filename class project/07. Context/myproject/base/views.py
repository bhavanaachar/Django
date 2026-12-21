# from django.shortcuts import render

# Create your views here.

# def home(request):
    # d = 'This is the second data from views'

    # c = 'This is the third data from views'

    # a = [10,20,30,40,50]

    # d={'d1':{'k1':'v1','k2':'v2','k3':'v3'},
    #    'd2':{'k1':'v1','k2':'v2','k3':'v3'},
    #    'd3':{'k1':'v1','k2':'v2','k3':'v3'}}

#     l=[{'k1':'1','k2':'2','k3':'3'},
#        {'k1':'v1','k2':'v2','k3':'v3'},
#        {'k1':'v1','k2':'v2','k3':'v3'}
#     ]

#     # return render(request, 'home.html', {
#     #     'data1': d,
#     #     'data2': c,
#     #     'data3': a
#     # })

#     return render(request,'home.html',{'dict':l})
# #we cannot pass other than dictionary
from django.shortcuts import render

def home(request):

    l = [
        {'k1': '1', 'k2': '2', 'k3': '3'},
        {'k1': 'v1', 'k2': 'v2', 'k3': 'v3'},
        {'k1': 'v1', 'k2': 'v2', 'k3': 'v3'}
    ]

    return render(request, 'home.html', {'dict': l})