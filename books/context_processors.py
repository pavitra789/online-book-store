from .models import Cart, Category


def cart_count(request):
    session_id = request.session.session_key
    count = 0
    if session_id:
        count = Cart.objects.filter(session_id=session_id).count()
    return {'cart_count': count}


def categories(request):
    return {'categories': Category.objects.all()}
