from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView

class UserLIst(APIView):
    def get(self,request):
        user_name = {"Name":["Naresh","Aravind","Vignesh","Rajesh"]}
        return Response(user_name)
