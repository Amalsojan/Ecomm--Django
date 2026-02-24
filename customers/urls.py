from django.urls import path
from . import views



urlpatterns = [
    path('account/', views.signup,name='account'), 
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

]