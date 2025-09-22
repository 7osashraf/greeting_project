from django.urls import path
from . import views

#appp name
app_name = 'greetings'

#URL patterns
urlpatterns = [
    path('', views.home, name='home'),                          
    path('greet/<str:name>/', views.greet_person, name='greet_person'),  
]