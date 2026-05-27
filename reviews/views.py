from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from . import forms

# Create your views here.

def thank(request):
    return render(request, "reviews/thank.html")

def index(request):
    form = forms.ReviewForm()
    if request.method == 'POST':                    
        return HttpResponseRedirect('/thank')

    else:        
        return render(request,"reviews/index.html", {"form":form})