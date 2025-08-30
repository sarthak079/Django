from django.urls import path,include
from .views import Movieapp, Movieappdetail
urlpatterns = [
    path('',Movieapp.as_view()),#endpoint is the url used to request an api
    path('<int:pk>/',Movieappdetail.as_view()),
]
