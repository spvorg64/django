from django.shortcuts import render


def my_render(*args, **kwargs):
    return render(*args, **kwargs)


def hello_there(request, kw1: str, kw2: str):
    if (request.method in ["GET", "HEAD", "TRACE", "OPTIONS", "CONNECT"]):
        return my_render(request, "a/template_a.html", {"method": request.method})
    return my_render(request, "a/template_a.html", {"my_kw": "my_arg"})
