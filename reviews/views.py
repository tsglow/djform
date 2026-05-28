from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from . import forms
from .models import Review
# Create your views here.

def thank(request):
    return render(request, "reviews/thank.html")


def index(request):    
    if request.method == 'POST':
        form = forms.ReviewForm(request.POST)        

        if form.is_valid():
            review = Review(
                user_name = form.cleaned_data['user_name'],
                review_text = form.cleaned_data['review_text'],
                rating = form.cleaned_data['rating']
                )
            review.save()                
            return HttpResponseRedirect('/thank')
        
    else : 
        form = forms.ReviewForm()        
    return render(request,"reviews/index.html", {"form":form})