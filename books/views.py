import json
import requests
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib import messages
from django.conf import settings
from .models import Book, Category, Subscriber, Cart, Order, OrderItem
from .forms import NewsletterForm, CheckoutForm


def get_session(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def index(request):
    categories = Category.objects.all()
    best_sellers = Book.objects.filter(is_best_seller=True)[:5]
    new_arrivals = Book.objects.filter(is_new_arrival=True)[:5]
    audiobooks = Book.objects.filter(is_audiobook=True)[:5]
    kids_books = Book.objects.filter(category__name__icontains='Children')[:4]
    manga_books = Book.objects.filter(category__name__icontains='Manga')[:4]
    form = NewsletterForm()
    return render(request, 'index.html', {
        'categories': categories,
        'best_sellers': best_sellers,
        'new_arrivals': new_arrivals,
        'audiobooks': audiobooks,
        'kids_books': kids_books,
        'manga_books': manga_books,
        'form': form,
    })


def book_list(request):
    books = Book.objects.all()
    categories = Category.objects.all()
    category_slug = request.GET.get('category')
    search_query = request.GET.get('search')
    if category_slug:
        books = books.filter(category__slug=category_slug)
    if search_query:
        books = books.filter(title__icontains=search_query)
    return render(request, 'book_list.html', {
        'books': books,
        'categories': categories,
        'selected_category': category_slug,
        'search_query': search_query,
    })


def book_detail(request, slug):
    book = get_object_or_404(Book, slug=slug)
    ai_summary = None
    return render(request, 'book_detail.html', {
        'book': book,
        'ai_summary': ai_summary,
    })


def get_ai_summary(request, slug):
    book = get_object_or_404(Book, slug=slug)
    api_key = getattr(settings, 'GEMINI_API_KEY', '')
    summary = None
    if api_key:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}"
            payload = {
                "contents": [{
                    "parts": [{"text": f"Provide a brief summary of the book '{book.title}' by {book.author} in 3-4 sentences."}]
                }]
            }
            headers = {'Content-Type': 'application/json'}
            response = requests.post(url, json=payload, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                candidates = data.get('candidates', [])
                if candidates:
                    summary = candidates[0].get('content', {}).get('parts', [{}])[0].get('text', '')
        except Exception:
            summary = None
    if not summary:
        summary = book.description[:300] + '...' if len(book.description) > 300 else book.description
    return JsonResponse({'summary': summary})


def add_to_cart(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    session_id = get_session(request)
    cart_item, created = Cart.objects.get_or_create(
        session_id=session_id,
        book=book,
        defaults={'quantity': 1}
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    messages.success(request, f'"{book.title}" added to cart!')
    return redirect(request.META.get('HTTP_REFERER', 'book-list'))


def cart_view(request):
    session_id = get_session(request)
    cart_items = Cart.objects.filter(session_id=session_id)
    total = sum(item.book.price * item.quantity for item in cart_items)
    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


def update_cart(request, item_id):
    cart_item = get_object_or_404(Cart, id=item_id)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
        else:
            cart_item.delete()
    return redirect('cart')


def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(Cart, id=item_id)
    cart_item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('cart')


def checkout(request):
    session_id = get_session(request)
    cart_items = Cart.objects.filter(session_id=session_id)
    if not cart_items:
        messages.warning(request, 'Your cart is empty!')
        return redirect('cart')
    total = sum(item.book.price * item.quantity for item in cart_items)
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                session_id=session_id,
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                address=form.cleaned_data['address'],
                city=form.cleaned_data['city'],
                state=form.cleaned_data['state'],
                zip_code=form.cleaned_data['zip_code'],
                total_amount=total,
            )
            for item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    book=item.book,
                    quantity=item.quantity,
                    price=item.book.price,
                )
            cart_items.delete()
            return redirect('checkout_success', order_id=order.id)
    else:
        form = CheckoutForm()
    return render(request, 'checkout.html', {
        'form': form,
        'cart_items': cart_items,
        'total': total,
    })


def checkout_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'checkout_success.html', {'order': order})


def subscribe(request):
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            Subscriber.objects.get_or_create(email=email)
            messages.success(request, 'Thank you for subscribing!')
        else:
            messages.error(request, 'Please enter a valid email address.')
    return redirect(request.META.get('HTTP_REFERER', 'home'))
