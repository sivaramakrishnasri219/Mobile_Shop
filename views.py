from django.shortcuts import render, redirect
from .models import Product, Cart
from django.contrib.auth.decorators import login_required

import razorpay
from django.conf import settings
from django.shortcuts import render


from django.shortcuts import render
from .models import Product
from django.db.models import Q

from django.db.models import Q

from django.shortcuts import render
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Product, Brand
from django.shortcuts import get_object_or_404

def home(request):
    products = Product.objects.all()
    brands = Product.objects.values_list('brand', flat=True).distinct()

    brand = request.GET.get('brand')
    price = request.GET.get('price')
    sort = request.GET.get('sort')

    if brand:
        products = products.filter(brand=brand)

    if price:
        products = products.filter(price__lte=price)

    if sort == "price_low":
        products = products.order_by('price')

    elif sort == "price_high":
        products = products.order_by('-price')

    context = {
        'products': products,
        'brands': brands
    }

    return render(request, 'home.html', context)





@login_required
def add_to_cart(request, id):
    product = Product.objects.get(id=id)
    Cart.objects.create(user=request.user, product=product)
    return redirect('cart')



@login_required
def cart_view(request):
    items = Cart.objects.filter(user=request.user)
    return render(request, 'cart.html', {'items': items})




from .models import Review
from django.contrib.auth.decorators import login_required
from django.db.models import Avg

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)

    reviews = product.reviews.all()
    average_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    similar_products = Product.objects.filter(
        brand=product.brand
    ).exclude(id=id)[:4]

    context = {
        'product': product,
        'similar_products': similar_products,
        'reviews': reviews,
        'average_rating': average_rating
    }

    return render(request, 'product_detail.html', context)


from django.shortcuts import redirect

@login_required
def add_review(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')

        Review.objects.create(
            product=product,
            user=request.user,
            rating=rating,
            comment=comment
        )

    return redirect('product_detail', id=id)





# def create_payment(request):
#     client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID,
#                                     settings.RAZORPAY_KEY_SECRET))

#     payment = client.order.create({
#         "amount": 50000,  # 500₹ in paise
#         "currency": "INR",
#         "payment_capture": 1
#     })

#     context = {
#         "payment": payment,
#         "key": settings.RAZORPAY_KEY_ID
#     }

#     return render(request, "payment.html", context)
