from django.http import HttpResponse
from django.views import View
from django.views.generic.detail import DetailView

from weather.html_weather import get_mild_html, get_heat_method_html, get_heat_get_html


class MildWeather(View):

    @staticmethod
    def mild_method(request):
        return HttpResponse(get_mild_html(), content_type="text/html")

    def get(self, request):
        return HttpResponse(get_mild_html(), content_type="text/html")


class HeatWeather(MildWeather):

    @staticmethod
    def heat_method(request) -> HttpResponse:
        return HttpResponse(get_heat_method_html(), content_type="text/html")

    def get(self, request):
        return HttpResponse(get_heat_get_html(), content_type="text/html")
