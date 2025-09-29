from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect


def world_view(request):
    return HttpResponse("This is a world view", content_type="text/html")
