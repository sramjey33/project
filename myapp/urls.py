from django.urls import path
from . import views

urlpatterns = [
    path('',            views.login_view,    name='login'),
    path('register/',   views.register_view, name='register'),
    path('logout/',     views.logout_view,   name='logout'),
    path('home/',       views.home_view,     name='home'),
    path('album/<int:album_id>/', views.album_view, name='album'),
    path('album/create/', views.create_album, name='create_album'),
    path('album/<int:album_id>/delete/', views.delete_album, name='delete_album'),
]
