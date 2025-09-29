from django.urls import path

from hello import views_hello

app_name = "hello_ns"


def _get_hello_route() -> str:
    return "hello/"


def _get_hello_view():
    return views_hello.hello_there


def _get_hello_kwargs() -> dict:
    return {"kw1": "hello1", "kw2": "there"}


def _get_hello_name() -> str:
    return "hello_there"


def _get_hello_redirect():
    return views_hello.hello_redirect


urlpatterns = [
    path(view=_get_hello_view(), kwargs=_get_hello_kwargs(), name=_get_hello_name(), route=_get_hello_route()),
]
