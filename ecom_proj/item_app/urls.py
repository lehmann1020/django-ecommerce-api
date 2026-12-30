from django.urls import path
from .views import AllItems, AnItem

urlpatterns = [
    path('items/', AllItems.as_view(), name='all_items'),
    path('items/<int:item_id>/', AnItem.as_view(), name='an_item'),
]
