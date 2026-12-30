from django.urls import path
from .views import CartView, CartItemsView, ACartItem, CheckOutView

urlpatterns = [
    path('cart/', CartView.as_view(), name='cart'),
    path('cart/checkout/', CheckOutView.as_view(), name='checkout'),
    path('cart-items/', CartItemsView.as_view(), name='cart_items'),
    path('cart-items/<int:cart_item_id>/', ACartItem.as_view(), name='cart_item'),
]
