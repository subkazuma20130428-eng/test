from django.shortcuts import render
from django.http import HttpResponse



def index3(request):
    if 'msg' in request.GET and 'title' in request.GET:
        title = request.GET['title']
        msg = request.GET['msg']
        params = {
            'title': title,
            'msg': msg,
        }
    else:
        params = {
            'title': 'hello',
            'msg': 'これはサンプルで作ったhelloのページです',
        }
    return render(request, 'hello/index.html', params)

def index2(request):
    params ={
        'title':'hello',
        'msg':'hello ページです',
        'name':'chika',
    }
    return render(request, 'hello/index.html', params)
# Create your views here.

def home(request):
    if 'dentaku1' not in request.GET or 'dentaku2' not in request.GET:
        return HttpResponse("Please provide 'dentaku1' and 'dentaku2' parameters in the URL.")
    else:
        msg = request.GET['dentaku1']
        msg2=request.GET['dentaku2']
        return HttpResponse("Your message: " + str(int(msg)+int(msg2)))

def home2(request, id, name, age):
    res = "Your name: {},Your id: {}, Your age: {}".format(name, id, age)
    return HttpResponse(res)
def index(request):
    return render(request, 'hello/index.html')