from django.urls import path
from members import views

# Create your views here.
urlpatterns=[
path('',views.index,name='my_index')
]