from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

class UserRole(APIView):
    def get(self,request):
        return Response({"Role":["Admin","Reviewer"]})