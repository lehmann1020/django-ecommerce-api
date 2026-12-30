from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework import status as s
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from .models import Item
from .serializers import ItemSerializer

# Create your views here.
"""
You'll likely want about 3 classes in this views.py:
1. something to interact with all (CRUD)
2. something to interact with 1 (CRUD)
3. something to grab by filter
"""
class AllItems(APIView):
    authentication_classes = []
    permission_classes = [ AllowAny ]
    
    def get(self, request):
        # category = request.GET.get("category")
        #https://www.django-rest-framework.org/api-guide/requests/#data
        #request.query_params is a more correctly named synonym for request.GET.
        category = request.query_params.get("category") 
        all_items = Item.objects.all()
        if category is None:
            items = all_items
        else:
            items = []
            for item in all_items:
                if item.category.lower() == category.lower():
                    items.append(item)
        return Response(ItemSerializer(items, many=True).data, status=s.HTTP_200_OK)
    
class AnItem(APIView):
    authentication_classes = []
    permission_classes = [ AllowAny ]
    
    def get(self, request, item_id):
        all_items = Item.objects.all()
        item = get_object_or_404(all_items, id=item_id)
        return Response(ItemSerializer(item).data, status=s.HTTP_200_OK)