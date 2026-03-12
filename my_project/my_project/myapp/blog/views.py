from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.utils import timezone


def welcome(request):
    return HttpResponse("Bem-vindo ao meu blog!")

def eco(request, texto):
    return HttpResponse(f"Você digitou: {texto}")

def info(request):
    dados = {
        "disciplina": "RAD",
        "framework": "Django",
        "semestre": "2025.2"
    }
    return JsonResponse(dados)

def home(request):
    contexto = {
        "usuario": "Igor",
        "is_logged_in": True,
        "role": "admin",
        "produtos": [
            {"nome": "Notebook", "preco": 3500},
            {"nome": "Mouse", "preco": 80},
            {"nome": "Teclado", "preco": 150}
        ],
        "data_atual": timezone.now()
    }

    return render(request, "blog/home.html", contexto)


def contato(request, telefone):
    return render(request, "blog/contato.html", {"telefone": telefone})