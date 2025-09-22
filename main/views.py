from django.http import HttpResponse


def home_view(request):
    return HttpResponse("Добро пожаловать на мой сайт!")


def about_view(request):
    return HttpResponse("Мы — команда разработчиков, создающая классные сайты.")


def contacts_view(request):
    return HttpResponse("Email: example@mail.com")


def user_view(request, username):
    return HttpResponse(f"Привет, {username}!")


def article_view(request, article_id):
    return HttpResponse(f"Статья №{article_id}")