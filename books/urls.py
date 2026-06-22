from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('books/', views.book_list, name='book-list'),
    path('book/<slug:slug>/', views.book_detail, name='book-detail'),
    path('book/<slug:slug>/ai-summary/', views.get_ai_summary, name='ai-summary'),
    path('add-to-cart/<int:book_id>/', views.add_to_cart, name='add-to-cart'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/update/<int:item_id>/', views.update_cart, name='update-cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove-from-cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/success/<int:order_id>/', views.checkout_success, name='checkout_success'),
    path('subscribe/', views.subscribe, name='subscribe'),
]
