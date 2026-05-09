from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator

from .forms import (
    CinemaForm,
    UserForm,
    CustomUserForm,
    ReviewForm,
    ReviewCommentForm
)

from .models import (
    Cinema,
    Comment,
    CustomUser,
    Review,
    ReviewComment
)


def index(request):
    cinemas = Cinema.objects.all()

    genre = request.GET.get('genre')
    if genre:
        cinemas = cinemas.filter(genre__iexact=genre)

    query = request.GET.get('query')
    if query:
        cinemas = cinemas.filter(name__icontains=query)

    paginator = Paginator(cinemas, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'cinema_list': page_obj,
    }

    return render(request, 'index.html', context)


@login_required
def edit_profile(request):
    user = request.user
    custom_user, created = CustomUser.objects.get_or_create(user=user)

    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=user)
        custom_user_form = CustomUserForm(
            request.POST,
            request.FILES,
            instance=custom_user
        )

        if user_form.is_valid() and custom_user_form.is_valid():
            user_form.save()
            custom_user_form.save()
            return redirect('critic:index')
    else:
        user_form = UserForm(instance=user)
        custom_user_form = CustomUserForm(instance=custom_user)

    context = {
        'user_form': user_form,
        'custom_user_form': custom_user_form
    }

    return render(request, 'edit_profile.html', context)


def detail(request):
    return render(request, 'detail.html')


def user_register(request):
    if request.user.is_authenticated:
        return redirect('critic:index')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        profile_pic = request.FILES.get('profile_pic')

        if User.objects.filter(username=username).exists():
            messages.error(
                request,
                'Username already exists. Please choose a different username.'
            )
        else:
            user = User.objects.create_user(
                username=username,
                password=password,
                email=email
            )
            user.save()

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)

                customuser = CustomUser.objects.create(user=user)
                customuser.profile_pic = profile_pic
                customuser.save()

                return redirect('critic:index')
            else:
                messages.error(
                    request,
                    'There was an issue with logging in. Please try again.'
                )

    return render(request, 'register.html')


def login_page(request):
    if request.user.is_authenticated:
        return redirect('critic:index')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('critic:index')

        error_message = 'Invalid username or password'
        return render(request, 'login.html', {'error_message': error_message})

    return render(request, 'login.html')


@login_required
def logout_function(request):
    logout(request)
    return redirect('critic:index')


def cinema_detail(request, id):
    cinema = get_object_or_404(Cinema, id=id)

    reviews = Review.objects.filter(cinema=cinema).select_related(
        'user'
    ).prefetch_related(
        'comments'
    ).order_by('-created_at')

    context = {
        'cinema': cinema,
        'reviews': reviews,
    }

    return render(request, 'cinema_detail.html', context)


@login_required
def add_review(request, cinema_id):
    cinema = get_object_or_404(Cinema, id=cinema_id)

    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.cinema = cinema
            review.user = request.user
            review.save()

            return redirect('critic:cinema_detail', id=cinema.id)

    else:
        form = ReviewForm()

    context = {
        'form': form,
        'cinema': cinema,
    }

    return render(request, 'add_review.html', context)


@login_required
def add_review_comment(request, review_id):
    review = get_object_or_404(Review, id=review_id)

    if request.method == 'POST':
        form = ReviewCommentForm(request.POST)

        if form.is_valid():
            review_comment = form.save(commit=False)
            review_comment.review = review
            review_comment.user = request.user
            review_comment.save()

    return redirect('critic:cinema_detail', id=review.cinema.id)


@login_required
def add_cinema(request):
    if request.method == 'POST':
        form = CinemaForm(request.POST, request.FILES)

        if form.is_valid():
            cinema = form.save(commit=False)
            cinema.user = request.user
            cinema.save()
            return redirect('critic:index')
    else:
        form = CinemaForm()

    return render(request, 'add.html', {'form': form})


@login_required
def update_cinema(request, id):
    cinema = get_object_or_404(Cinema, id=id)

    if not (cinema.user == request.user or request.user.is_superuser):
        return redirect('critic:index')

    if request.method == 'POST':
        form = CinemaForm(request.POST, request.FILES, instance=cinema)

        if form.is_valid():
            form.save()
            return redirect('critic:index')
    else:
        form = CinemaForm(instance=cinema)

    return render(request, 'update.html', {'form': form, 'cinema': cinema})


@login_required
def delete_cinema(request, id):
    cinema = get_object_or_404(Cinema, id=id)

    if not (cinema.user == request.user or request.user.is_superuser):
        return redirect('critic:index')

    if request.method == 'POST':
        cinema.delete()
        return redirect('critic:index')

    return render(request, 'delete.html', {'cinema': cinema})


# Old movie comment function.
# Keep it for now. Later we can remove it after the new review system works.
@login_required
def add_comment(request, movie_id):
    if request.method == 'POST':
        comment = request.POST.get('comment')
        cinema = get_object_or_404(Cinema, id=movie_id)

        Comment.objects.create(
            user=request.user,
            cinema=cinema,
            comment=comment
        )

        return redirect('critic:cinema_detail', id=movie_id)