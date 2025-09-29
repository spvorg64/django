from django.urls import path

from tuple import views_tuple


def urls(x) -> tuple:
    return (
        [
            path("tuple/", views_tuple.world_view),
        ],
        "",
        ""
    )
