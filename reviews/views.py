from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.views import View
from . import forms
from .models import Review
# Create your views here.

def thank(request):
    return render(request, "reviews/thank.html")


class ReviewView(View):
    def get(self, request):
        form = forms.ReviewForm()        
        return render(request,"reviews/index.html", {"form":form})

    
    def post(self, request):
        form = forms.ReviewForm(request.POST)        
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/thank')

        return render(request,"reviews/index.html", {"form":form})  