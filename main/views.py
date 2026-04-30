from django.shortcuts import render
from django.http import HttpResponse

def index(request):

    context={
        'title':'Home',
        'content':'Welcome to the home page',
        'list': ['first','second'],
        'dict': {'first':1,
                 'second':2,
                 'third':3,
                 'fourth':4},
        'bool': True,
    }

    return render(request,'main/index.html',context)

def about(request):
    return  HttpResponse("About page")
