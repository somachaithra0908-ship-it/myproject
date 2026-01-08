from django.urls import path
from .views import home
from . import views

urlpatterns = [
    path('', home, name='home'),
    path('edit/<int:id>/', views.edit_contact, name='edit_contact'),

]
