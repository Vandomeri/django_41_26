from django.shortcuts import render
from .models import Zayavki
# Create your views here.

def index(request):
    zayavki = Zayavki.objects.filter()
    return render(request, "index.html", context={
        'zayavki': zayavki
    })
