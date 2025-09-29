from django.urls import path

import weather
from weather.views_weather import MildWeather, HeatWeather

urlpatterns = [
    path(view=MildWeather.as_view(), kwargs={}, name="mild_weather", route="mild/"),
    path(view=HeatWeather.as_view(), kwargs={}, name="heat_weather", route="heat/"),
    path("heat_method/", HeatWeather.heat_method),
]
