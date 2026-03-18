from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_page, name='order_page'),
    path('bill/', views.bill_page, name='bill_page'),
]
