
from django.shortcuts import render

def quiz(request):

    if request.method == "POST":
        score = 0

        answer1 = request.POST.get("q1")
        answer2 = request.POST.get("q2")
        answer3 = request.POST.get("q3")
        answer4 = request.POST.get("q4")
        answer5 = request.POST.get("q5")
        answer6 = request.POST.get("q6")
        answer7 = request.POST.get("q7")
        answer8 = request.POST.get("q8")
        answer9 = request.POST.get("q9")
        answer10 = request.POST.get("q10")

        if answer1 == '**':
            score += 1
        if answer2 == 'False':
            score += 1
        if answer3 == '28':
            score += 1
        if answer4 == 'and':
            score += 1
        if answer5 == 'False':
            score += 1
        if answer6 == '5':
            score += 1
        if answer7 == '30':
            score += 1
        if answer8 == '%':
            score += 1
        if answer9 == '==':
            score += 1
        if answer10 == '5.0':
            score += 1

        return render(request, "res.html", {"score": score})

    return render(request, "quiz.html")
