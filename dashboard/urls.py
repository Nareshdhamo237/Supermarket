from django.urls import path
from .views import ProductDetails,ProductSize

urlpatterns = [
    path('product/',ProductDetails.as_view(),name='product'),
    path('productsize/',ProductSize.as_view(),name='productsize')
]