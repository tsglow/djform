from django.urls import path
from . import views

urlpatterns = [
    path('', views.ReviewView.as_view(), name="index" ),
    path('thank', views.thank, name="thank"),
]
