from tkinter.constants import UNITS

from django.http import HttpRequest, HttpResponse, HttpResponseNotAllowed

from goodbye.html_goodbye import get_goodbye_html

METHODS = ["GET", "DELETE", ]

def ns():
    return HttpResponseNotAllowed()

def handle_goodbye(request: HttpRequest, kw1: str, kw2: str):

    if request.method not in METHODS:
        return HttpResponse(get_goodbye_html(kw1, kw2), content_type="text/html")

    return ns()


def goodbye_fornow(request, kw1: str, kw2: str):
    return handle_goodbye(request, kw1, kw2)
