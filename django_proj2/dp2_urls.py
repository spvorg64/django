from django.urls import include, path

import weather.urls_weather

urlpatterns = [
    path(view=include(weather.urls_weather), route="dp2/"),
]
