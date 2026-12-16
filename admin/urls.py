from django.urls import path
from .views import UserRole
urlpatterns =[
    path('userrole/',UserRole.as_view(),name='userrole')
]