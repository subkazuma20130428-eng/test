from django.shortcuts import render, redirect
from django.http import HttpResponse



def index3(request):
    # `home.html` doesn't require a context dictionary, so render without params
    return render(request, 'hello/home.html')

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
    return render(request, 'hello/main.html')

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
def look_for_it(request,diff):
    if diff not in ['easy','normal','hard','extreme','hell','lunatic']:
        return redirect('home')
    quizelen=0
    if diff == 'easy':
        quizelen=50
    if diff == 'normal':
        quizelen=200
    if diff == 'hard':
        quizelen=300
    if diff == 'extreme':
        quizelen=500
    if diff == 'hell':
        quizelen=800
    if diff == 'lunatic':
        quizelen=1000
    shuffle_list = list(range(quizelen))
    random.shuffle(shuffle_list)

    params = {
        'title': '😊をさがせ！',
        'msg': '😊を3つさがしてね！',
        'tachi': range(quizelen),
        'random_number1': shuffle_list[0],
        'random_number2': shuffle_list[1],
        'random_number3': shuffle_list[2],
        'count': 0,
        'isNum1Correct':0,
        'isNum2Correct':0,
        'isNum3Correct':0,
        'diff': diff

    }
    return render(request, 'hello/look_for_it.html', params)

def zannnenn(request):
    params = {
        'title': 'あちゃ～',
        'msg': '残念～違います',
    }
    return render(request, 'hello/zannnenn.html', params)

def seikai(request):
    seikainum = request.POST.get('seikainum')
    random_number1 = request.POST.get('random_number1')
    random_number2 = request.POST.get('random_number2')
    random_number3 = request.POST.get('random_number3')
    isNum1Correct = int(request.POST.get('isNum1Correct'))
    isNum2Correct = int(request.POST.get('isNum2Correct'))
    isNum3Correct = int(request.POST.get('isNum3Correct'))
    diff = request.POST.get('diff')
    quizelen=0
    if diff == 'easy':
        quizelen=50
    if diff == 'normal':
        quizelen=200
    if diff == 'hard':
        quizelen=300
    if diff == 'extreme':
        quizelen=500
    if diff == 'hell':
        quizelen=800
    if diff == 'lunatic':
        quizelen=1000
    if seikainum == random_number1:
        isNum1Correct=1
    if seikainum == random_number2:
        isNum2Correct=1
    if seikainum == random_number3:
        isNum3Correct=1

    count = isNum1Correct + isNum2Correct + isNum3Correct

    if count == 3:
        return render(request, 'hello/next.html')

    params = {
        'title': '😊をさがせ！',
        'msg': '😊を3つさがしてね！',
        'tachi': range(quizelen),
        'random_number1': int(random_number1),
        'random_number2': int(random_number2),
        'random_number3': int(random_number3),
        'count': count,
        'isNum1Correct': isNum1Correct,
        'isNum2Correct': isNum2Correct,
        'isNum3Correct': isNum3Correct,
        'diff': diff
    }
    return render(request, 'hello/look_for_it.html', params)