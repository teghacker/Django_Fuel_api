from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, LoginForm, RatingForm
from .models import Category, Place, Rating, Price
from django.db.models import Q

def home(request):
    categories = Category.objects.all()

    # Boshlang'ich queryset
    qs = Place.objects.all()

    # GET parametrlari
    category = request.GET.get('category')
    q = request.GET.get('q')
    region = request.GET.get('region')
    district = request.GET.get('district')
    sort = request.GET.get('sort')

    # Category bo‘yicha filtr
    if category:
        qs = qs.filter(category__slug=category)

    # Qidiruv (name, address, region)
    if q:
        qs = qs.filter(
            Q(name__icontains=q) |
            Q(address__icontains=q) |
            Q(region__icontains=q)
        )

    # Region bo‘yicha filtr
    if region:
        qs = qs.filter(region__iexact=region)

    # District bo‘yicha filtr
    if district:
        qs = qs.filter(district__iexact=district)

    # Saralash bo‘yicha filtr
    if sort == 'rating_desc':
        qs = sorted(qs, key=lambda p: (p.average_rating() or 0), reverse=True)

    # Unikal viloyatlar va tumanlar
    regions = Place.objects.values_list('region', flat=True).distinct()
    districts = Place.objects.values_list('district', flat=True).distinct()

    return render(request, 'places/home.html', {
        'places': qs,
        'categories': categories,
        'regions': regions,
        'districts': districts,
        'selected_category': category,
        'selected_region': region,
        'selected_district': district,
    })


def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'places/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(request, username=form.cleaned_data['username'], password=form.cleaned_data['password'])
            if user:
                login(request, user)
                return redirect('home')
            else:
                form.add_error(None, 'Invalid credentials')
    else:
        form = LoginForm()
    return render(request, 'places/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

def place_detail(request, pk):
    place = get_object_or_404(Place, pk=pk)
    if request.method == 'POST' and request.user.is_authenticated:
        form = RatingForm(request.POST)
        if form.is_valid():
            Rating.objects.update_or_create(user=request.user, place=place, defaults={
                'score': form.cleaned_data['score'],
                'comment': form.cleaned_data.get('comment', '')
            })
            return redirect('place_detail', pk=pk)
    else:
        form = RatingForm()
    return render(request, 'places/detail.html', {'place': place, 'form': form})

@login_required
def profile(request):
    return render(request, 'places/profile.html', {})
