import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import Album, AlbumPhoto


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
        messages.error(request, 'Invalid username or password.')
    return render(request, 'myapp/login.html', {})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
        return render(request, 'myapp/login.html', {'reg_form': form})
    return redirect('login')


# Accept GET and POST — works with both Django 4 and Django 5
@require_http_methods(["GET", "POST"])
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def home_view(request):
    albums = Album.objects.filter(user=request.user).prefetch_related('photos').order_by('-created_at')
    return render(request, 'myapp/home.html', {'albums': albums, 'user': request.user})


@login_required(login_url='login')
def album_view(request, album_id):
    album = get_object_or_404(Album, id=album_id, user=request.user)
    photos = list(album.photos.order_by('order'))
    return render(request, 'myapp/album.html', {
        'album': album,
        'photos': photos,
        'user': request.user,
    })


@login_required(login_url='login')
def create_album(request):
    if request.method == 'POST':
        name = request.POST.get('name', 'My Album').strip() or 'My Album'
        album = Album.objects.create(user=request.user, name=name)
        files = request.FILES.getlist('photos')
        for i, f in enumerate(files[:10]):
            AlbumPhoto.objects.create(album=album, image=f, order=i, caption=f"Photo {i+1}")
        return redirect('album', album_id=album.id)
    return redirect('home')


@login_required(login_url='login')
def delete_album(request, album_id):
    album = get_object_or_404(Album, id=album_id, user=request.user)
    album.delete()
    return redirect('home')
