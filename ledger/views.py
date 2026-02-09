from django.shortcuts import render
from django.http import HttpResponse

def recipeslist(request):
    ctx={
        
    }
    return render(request, 'recipeslist.html',ctx)

