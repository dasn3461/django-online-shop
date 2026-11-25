
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages

from .models import Product, Variation, ReviewRating
from .forms import ReviewForm

from category.models import Category
from carts.models import CartItem
from carts.views import _cart_id
from orders.models import OrderProduct


# Store
def store(request, category_slug=None):

    categories = None

    if category_slug is not None:
        categories = get_object_or_404(Category, slug=category_slug)

        products = Product.objects.filter(
            category=categories,
            is_available=True
        )

        paginator = Paginator(products, 1)

    else:
        products = Product.objects.filter(
            is_available=True
        ).order_by('id')

        paginator = Paginator(products, 3)

    page = request.GET.get('page')
    paged_products = paginator.get_page(page)

    product_count = products.count()

    context = {
        'products': paged_products,
        'product_count': product_count,
    }

    return render(request, 'store/store.html', context)


# Product Details

def product_detail(request, category_slug, product_slug):

    single_product = get_object_or_404(
        Product,
        category__slug=category_slug,
        slug=product_slug
    )

    in_cart = CartItem.objects.filter(
        cart__cart_id=_cart_id(request),
        product=single_product
    ).exists()

    # Check login status for review
    orderproduct = request.user.is_authenticated

    # Get the reviews
    reviews = ReviewRating.objects.filter(
        product_id=single_product.id,
        status=True
    )

    context = {
        'single_product': single_product,
        'in_cart': in_cart,
        'orderproduct': orderproduct,
        'reviews': reviews,
        'colors': single_product.variation_set.colors(),
        'sizes': single_product.variation_set.sizes(),
    }

    return render(request, 'store/product_detail.html', context)



# Search
def search(request):

    products = Product.objects.filter(
        is_available=True
    ).order_by('id')

    if 'keyword' in request.GET:
        keyword = request.GET['keyword']

        if keyword:
            products = products.filter(
                Q(product_name__icontains=keyword) |
                Q(description__icontains=keyword)
            )

    product_count = products.count()

    context = {
        'products': products,
        'product_count': product_count,
    }

    return render(request, 'store/store.html', context)


# Submit Review
def submit_review(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    if not request.user.is_authenticated:
        messages.error(request, 'Please login to submit a review.')
        return redirect('login')

    if request.method == 'POST':

        review = ReviewRating.objects.filter(
            user=request.user,
            product=product
        ).first()

        form = ReviewForm(request.POST, instance=review)

        if form.is_valid():

            data = form.save(commit=False)

            data.product = product
            data.user = request.user
            data.ip = request.META.get('REMOTE_ADDR', '')

            data.save()

            if review:
                messages.success(
                    request,
                    'Thank You! Your review has been Updated.'
                )
            else:
                messages.success(
                    request,
                    'Thank You! Your review has been Submitted.'
                )

        else:
            messages.error(
                request,
                'Please check your review information.'
            )

        return redirect(product.get_url())

    return redirect(product.get_url())
