from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.views import View
from django.views.generic.base import TemplateView
from django.views.generic import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from .models import Review
from .forms import ReviewForm
# Create your views here.

class DetailView(DetailView):
    template_name = "reviews/detail.html"
    model = Review
    context_object_name = "review"
    

class ReviewListView(ListView):
    template_name = "reviews/list.html"
    model = Review    


class ThankView(TemplateView):
    template_name = "reviews/thank.html" 

    def get_context_data(self, **kwargs):        
        context = super().get_context_data(**kwargs)
        context["message"] = "this works!"
        return context

class ReviewView(CreateView):
    template_name = "reviews/index.html"
    form_class = ReviewForm
    success_url = "/thank"

'''
class ReviewView(FormView):
    template_name = "reviews/index.html"
    form_class = forms.ReviewForm
    success_url = "/thank"

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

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
'''
