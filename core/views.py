from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Count
from django.utils import timezone
from .models import User, Product, Wishlist, FlashSale
from .forms import SignUpForm, LoginForm, ProductForm


def home(request):
    products = Product.objects.filter(is_active=True)[:20]
    flash_sales = FlashSale.objects.filter(end_time__gt=timezone.now()).select_related('product')
    flash_products = [fs.product for fs in flash_sales]
    categories = [
        {'name': 'Electronics', 'slug': 'electronics', 'icon': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2"/><line x1="8" y1="21" x2="16" y2="21"/><line x1="12" y1="17" x2="12" y2="21"/></svg>'},
        {'name': 'Stationery', 'slug': 'stationery', 'icon': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M17 3a2.828 2.828 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5L17 3z"/></svg>'},
        {'name': 'Books', 'slug': 'books', 'icon': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/><line x1="9" y1="7" x2="16" y2="7"/><line x1="9" y1="11" x2="14" y2="11"/></svg>'},
        {'name': 'Furniture', 'slug': 'furniture', 'icon': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 9V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v3"/><path d="M2 11v5a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-5a2 2 0 0 0-4 0v2H6v-2a2 2 0 0 0-4 0z"/><line x1="4" y1="18" x2="4" y2="21"/><line x1="20" y1="18" x2="20" y2="21"/></svg>'},
        {'name': 'Sports & Fitness', 'slug': 'sports', 'icon': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 6.5L17.5 17.5"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/><path d="M3 10l3.5-3.5"/><path d="M17 14l3.5 3.5"/><path d="M14 3l3.5 3.5"/><path d="M3.5 17.5L7 14"/></svg>'},
        {'name': 'Bags', 'slug': 'bags', 'icon': '<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>'},
    ]
    context = {
        'products': products,
        'flash_products': flash_products,
        'flash_sales': flash_sales,
        'categories': categories,
    }
    return render(request, 'home.html', context)


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')


@login_required
def dashboard(request):
    user = request.user
    total_listings = user.products.count()
    active_listings = user.products.filter(is_active=True).count()
    wishlist_count = user.wishlists.count()
    my_products = user.products.all()
    context = {
        'total_listings': total_listings,
        'active_listings': active_listings,
        'wishlist_count': wishlist_count,
        'my_products': my_products,
        'can_post': user.can_post,
        'listing_limit': user.listing_limit,
        'product_count': user.product_count,
    }
    return render(request, 'dashboard.html', context)


@login_required
def post_item(request):
    user = request.user
    if not user.can_post:
        messages.warning(request, 'You\'ve reached the free listing limit. Subscribe to post more!')
        return redirect('subscribe')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = user
            if not user.can_post:
                return redirect('subscribe')
            product.save()
            messages.success(request, 'Product posted successfully!')
            return redirect('dashboard')
    else:
        form = ProductForm()

    return render(request, 'post_item.html', {'form': form})


@login_required
def edit_item(request, pk):
    product = get_object_or_404(Product, pk=pk, seller=request.user)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'post_item.html', {'form': form, 'editing': True, 'product': product})


@login_required
def delete_item(request, pk):
    product = get_object_or_404(Product, pk=pk, seller=request.user)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
    return redirect('dashboard')


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    is_wishlisted = False
    if request.user.is_authenticated:
        is_wishlisted = Wishlist.objects.filter(user=request.user, product=product).exists()
    related_products = Product.objects.filter(
        category=product.category, is_active=True
    ).exclude(pk=pk)[:4]
    context = {
        'product': product,
        'is_wishlisted': is_wishlisted,
        'related_products': related_products,
    }
    return render(request, 'product_detail.html', context)


def search(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    products = Product.objects.filter(is_active=True)

    if query:
        products = products.filter(Q(title__icontains=query) | Q(description__icontains=query))
    if category:
        products = products.filter(category=category)
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    categories = Product.CATEGORY_CHOICES
    context = {
        'products': products,
        'query': query,
        'category': category,
        'min_price': min_price,
        'max_price': max_price,
        'categories': categories,
    }
    return render(request, 'search.html', context)


@login_required
def subscribe(request):
    return render(request, 'subscribe.html')


@login_required
def toggle_wishlist(request, pk):
    product = get_object_or_404(Product, pk=pk)
    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, product=product)
    if not created:
        wishlist_item.delete()
        messages.success(request, 'Removed from wishlist')
    else:
        messages.success(request, 'Added to wishlist')
    return redirect('product_detail', pk=pk)


@login_required
def wishlist(request):
    items = Wishlist.objects.filter(user=request.user).select_related('product')
    return render(request, 'wishlist.html', {'items': items})


def api_products(request):
    """JSON API for products"""
    products = Product.objects.filter(is_active=True).values(
        'id', 'title', 'category', 'price', 'location', 'image', 'created_at'
    )
    return JsonResponse(list(products), safe=False)
