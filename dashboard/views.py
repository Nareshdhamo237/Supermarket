from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from django.core.cache import cache
# Create your views here.

class ProductDetails(APIView):      
    def get(self,request):  
        # product = [{"S.no":1,"Name":"couple T-shirt","size":"M"},{"S.no":"2","Name":"Brand Shirt","size":"L"}]
        product = cache.get("product:01")
        if not product:
            print("inside")
            product = [{"S.no":1,"Name":"couple T-shirt","size":"M"},\
                {"S.no":"2","Name":"Brand Shirt","size":"L"}]
            cache.set("product:01",product)
            return Response(product)
        return Response(product)#

class ProductSize(APIView):
    def get(self,request):
        Size= ["S","M","L","XL","XXL"]
        return Response({"Size":Size})
