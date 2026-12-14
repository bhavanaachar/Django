#here we are going to write our business logic

from django.http import HttpResponse


# def r1(request):
#     print('This is the request:',request)
#     return HttpResponse('This is your first response to browser!!')

# def r2(request):
#     d='This is ur second response'
#     return HttpResponse(d)

def a1(request):
    return HttpResponse('this is ur a1 view function')

def s2(request):
    return HttpResponse("This from s2 view function")

def d3(request):
    return HttpResponse("This is the last view function")