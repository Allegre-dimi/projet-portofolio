from django.shortcuts import render

# Create your views here.

def PageHome(request):
    return render(request, "pages/index.html")


def PageAbout(request):
    return render(request, "pages/about.html")


def PageServices(request):
    return render(request, "pages/services.html")


def PageAchievement(request):
    return render(request, "pages/achievements.html")


def PageBlog(request):
    return render(request, "pages/blog.html")

def PageContact(request):
    return render(request, "pages/contact.html")