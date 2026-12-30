from rest_framework.serializers import ModelSerializer
from .models import Item

class ItemSerializer(ModelSerializer):
    class Meta:
        model = Item
        fields = ['id', 'price', 'name', 'category']
        # extra_fields = {
        #     'client':{"write_only":True}
        # }