from django.urls import path
from . import views

app_name = 'critic'

urlpatterns = [
    path('', views.index, name='index'),
    path('detail/', views.detail, name='detail'),

    path('cinema-detail/<int:id>/', views.cinema_detail, name='cinema_detail'),

    path('add/', views.add_cinema, name='add_cinema'),
    path('update/<int:id>/', views.update_cinema, name='update_cinema'),
    path('delete/<int:id>/', views.delete_cinema, name='delete_cinema'),

    # Old movie comment URL
    path('add_comment/<int:movie_id>/', views.add_comment, name='add_comment'),

    # New review system URLs
    path('cinema/<int:cinema_id>/add-review/', views.add_review, name='add_review'),
    path('review/<int:review_id>/add-comment/', views.add_review_comment, name='add_review_comment'),

    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('register-page/', views.user_register, name='register_page'),
    path('login-page/', views.login_page, name='login_page'),
    path('logout-user/', views.logout_function, name='logout'),
]