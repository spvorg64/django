from django.urls import include, path

import goodbye.urls_goodbye
import weather
from weather import urls_weather

import tuple
from tuple import urls_tuple

urlpatterns = [

    path(
        view=include(namespace="goodbye_ns", arg=([
                                                      path(view=include(arg=goodbye.urls_goodbye),
                                                           kwargs={"kw1": "arg1", "kw2": "arg2"},
                                                           name="goodbye_fornow",
                                                           route="bye2/"),
                                                  ], "app_namespace")
                     ), route="bye1/"),

    path(view=include(weather.urls_weather), route="weather/"),
    path("tuple/", tuple.urls_tuple.urls),
]
