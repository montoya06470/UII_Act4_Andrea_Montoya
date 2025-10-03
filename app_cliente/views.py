from django.shortcuts import render

# Create your views here.

def index(request):
    clientes = [
        {"nombre": "Alice Johnson", "email": "alice@example.com", "telefono": "555-1234"},
        {"nombre": "Bob Williams", "email": "bob@example.com", "telefono": "555-5678"},
        {"nombre": "Charlie Brown", "email": "charlie@example.com", "telefono": "555-9012"},
    ]
    context = {
        'clientes': clientes
    }
    return render(request, 'index.html', context)