# from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse('Olá, mundo! Bem-vindo ao meu primeiro site Django 🚀')