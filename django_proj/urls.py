from django.urls import include, path

import routes.views_routes

# using the next two will hide the "hello_there" critical node in the SCIP index
# import hello
# from hello.views_hello import hello_there
# using the next one will show the "hello_there" critical node in the SCIP index
import hello.views_hello

import routes

urlpatterns = [
    path("list_routes/", routes.views_routes.list_routes),
    path("", include("method.urls_method")),
    path(view=hello.views_hello.hello_there, kwargs={"kw1": "hello1", "kw2": "there"}, route="hello/"),
    path(view=include("django_proj.urls2"), route="urls2/"),
]
