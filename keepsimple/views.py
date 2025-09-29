from django.shortcuts import render

# Create your views here.
def index(request):
    context = {}
    return render(request, "keepsimple/index.html", context=context)


def single(request):
    context = {}
    return render(request, "keepsimple/single.html", context=context)


def archives(request):
    context = {}
    return render(request, "keepsimple/archives.html", context=context)


def blog(request):
    context = {}
    return render(request, "keepsimple/blog.html", context=context)


def page(request):
    context = {}
    return render(request, "keepsimple/page.html", context=context)


def demo(request):
    context = {}
    return render(request, "keepsimple/demo.html", context=context)