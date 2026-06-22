from django.contrib import admin
from .models import Category, Book, Subscriber, Cart, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ['title', 'author', 'category', 'price', 'rating', 'is_best_seller', 'is_new_arrival', 'stock']
    list_filter = ['category', 'is_best_seller', 'is_new_arrival', 'is_audiobook']
    search_fields = ['title', 'author']
    list_editable = ['is_best_seller', 'is_new_arrival', 'stock']


@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ['email', 'subscribed_at', 'is_active']
    list_filter = ['is_active']
    search_fields = ['email']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['session_id', 'book', 'quantity', 'added_at']
    search_fields = ['session_id']


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['book', 'quantity', 'price']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline]
    list_display = ['id', 'full_name', 'email', 'total_amount', 'created_at', 'is_completed']
    list_filter = ['is_completed', 'created_at']
    search_fields = ['full_name', 'email']
    readonly_fields = ['session_id', 'full_name', 'email', 'address', 'city', 'state', 'zip_code', 'total_amount', 'created_at']
