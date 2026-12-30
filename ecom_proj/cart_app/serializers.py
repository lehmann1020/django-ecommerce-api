from rest_framework.serializers import ModelSerializer, ValidationError
from item_app.serializers import ItemSerializer
from .models import Cart_item

class CartItemSerializer(ModelSerializer):
    item = ItemSerializer()
    class Meta:
        model = Cart_item
        fields = [
            'id',
            'item',
            'quantity'
        ]
        
    def validate_quantity(self, value):
        if value < 1:
            raise ValidationError("Quantity must be 1 or greater")
        return value
            
  
        