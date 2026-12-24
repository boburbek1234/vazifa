from django.shortcuts import render
from .models import Portfolio

def base(request):
    return render(request, 'base.html')

def about(request):
    return render(request, 'about.html')

def portfolio(request):
    portfolios = Portfolio.objects.all()
    return render(request, 'portfolio.html', {
        'portfolio': portfolios
    })

def contact(request):
    return render(request, 'contact.html')