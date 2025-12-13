from django.shortcuts import render
from django.http import HttpResponse



def index3(request):
    if 'msg' in request.GET and 'title' in request.GET:
        title = request.GET['title']
        msg = request.GET['msg']
        params = {
            'title': title,
            'msg': msg,
            'goto': 'next'
        }
    else:
        params = {
            'title': 'hello',
            'msg': 'これはサンプルで作ったhelloのページです',
            'goto': 'next'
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

    params['goto'] = 'next'
    return render(request, 'look_for_it/index.html', params)

def next(request):
    params = {
        'title': 'おめでとう！',
        'msg': '😊を３個見つけられましたね！',
        'goto': 'index',
    }
    return render(request, 'hello/index.html', params)

def test(request):
    params = {
        'title': 'testページ',
        'msg': 'これはtestページです',
        'numbers': [1, 2, 3, 4, 5],
        'items': ['apple', 'carrot', 'banana', 'broccoli']
    }
    return render(request, 'hello/test.html',params)

import random
def look_for_it(request):
    shuffle_list = list(range(500))
    random.shuffle(shuffle_list)

    params = {
        'title': '😊をさがせ！',
        'msg': '😊を3つさがしてね！',
        'tachi': range(500),
        'random_number1': shuffle_list[0],
        'random_number2': shuffle_list[1],
        'random_number3': shuffle_list[2],
    }
    return render(request, 'hello/look_for_it.html', params)
