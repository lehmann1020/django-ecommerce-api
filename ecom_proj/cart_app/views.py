from django.shortcuts import get_object_or_404
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import CartItemSerializer
from rest_framework import status as s
from item_app.models import Item
from cart_app.models import Cart_item

"""
You'll need one singular view here which will account for cart actions.
"""

class CartView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        cart_items = request.user.cart.cart_items.all()
        
        total = 0
        for cart_item in cart_items:
            total += cart_item.item.price * cart_item.quantity
            
        return Response(
            {
                "cart_items": CartItemSerializer(cart_items, many=True).data,
                "total_price": total,
            },
            status=s.HTTP_200_OK
        )
        
class CartItemsView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
        
    
    def get(self, request):
        cart_items = request.user.cart.cart_items.all()
        return Response(CartItemSerializer(cart_items, many=True).data, status=s.HTTP_200_OK)
    
    def post(self, request):
        item_id = request.data.get("item")
        try:
            item = Item.objects.get(id=item_id)
        except Item.DoesNotExist:
            return Response({"item": "Item not found."}, status=s.HTTP_400_BAD_REQUEST)
        
        cart_item, created = Cart_item.objects.get_or_create(
            cart=request.user.cart,
            item=item,
        )
        if not created:
            cart_item.quantity += 1
            cart_item.save()

        if created:
            status_code = s.HTTP_201_CREATED
        else:
            status_code = s.HTTP_200_OK

        return Response(CartItemSerializer(cart_item).data, status=status_code)

class ACartItem(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, cart_item_id):
        cart_item = get_object_or_404(request.user.cart.cart_items, id=cart_item_id)
        return Response(CartItemSerializer(cart_item).data, status=s.HTTP_200_OK)
    
    def patch(self, request, cart_item_id):
        cart_item = get_object_or_404(request.user.cart.cart_items, id=cart_item_id)
        serializer = CartItemSerializer(cart_item, data = request.data, partial = True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=s.HTTP_200_OK)
    
    def delete(self, request, cart_item_id):
        cart_item = get_object_or_404(request.user.cart.cart_items, id=cart_item_id)
        cart_item.delete()
        return Response(status=s.HTTP_204_NO_CONTENT)
    
class CheckOutView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        request.user.cart.cart_items.all().delete()
        return Response(status=s.HTTP_204_NO_CONTENT)