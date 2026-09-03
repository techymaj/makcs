from django.urls import path
from . import views

urlpatterns = [
    path('resources/', views.index), # makcs.dev/resources
    path('resources/<int:pk>', views.resource_detail),
]