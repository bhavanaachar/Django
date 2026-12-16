
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')


def main(request):
    return render(request, 'main.html')


def response(request, num):

    print('The value:', num)

    if num == 1:
        return render(request, 'response1.html')

    elif num == 2:
        return render(request, 'response2.html')

    elif num == 3:
        return render(request, 'response3.html')
    
def any(req, value):
    print('The value getting from the browser:', value)

    return render(req, 'any.html')