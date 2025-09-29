from django.urls import path

from goodbye.views_goodbye import goodbye_fornow as bye_bye

app_name = "goodbye_ns"

urlpatterns = [
    path(view=bye_bye, kwargs={"kw1": "arg1", "kw2": "arg2"}, name="goodbye_fornow", route="bye3/"),
]
