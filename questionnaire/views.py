
from django.shortcuts import render, redirect
from .models import Questionnaire


def home(request):
    if request.method == "POST":
        Questionnaire.objects.create(
            first_name=request.POST.get("first_name", ""),
            last_name=request.POST.get("last_name", ""),
            middle_name=request.POST.get("middle_name", ""),
            birth_date=request.POST.get("birth_date"),
            about=request.POST.get("about", ""),
            likes=request.POST.get("likes", ""),
            dislikes=request.POST.get("dislikes", ""),
            hobbies=request.POST.get("hobbies", ""),
            favorite_music=request.POST.get("favorite_music", ""),
            favorite_food=request.POST.get("favorite_food", ""),
            dreams=request.POST.get("dreams", ""),
            communication=request.POST.get("communication", ""),
            wishes=request.POST.get("wishes", ""),
            opinion_about_me=request.POST.get("opinion_about_me", ""),
            things_to_try_together=request.POST.get("things_to_try_together", ""),
        )
        return redirect("success")

    return render(request, "questionnaire/home.html")


def success(request):
    return render(request, "questionnaire/success.html")
