from django.urls import path
from . import views

urlpatterns = [
    # Auth Routes
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Core Feed
    path('', views.feed_view, name='feed'),
    
    # Profile Routes
    path('profile/edit/', views.edit_profile_view, name='edit_profile'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    
    # Post Routes
    path('post/<int:pk>/', views.post_detail_view, name='post_detail'),
    path('post/<int:pk>/edit/', views.edit_post_view, name='edit_post'),
    path('post/<int:pk>/delete/', views.delete_post_view, name='delete_post'),
    
    # AJAX / API Routes
    path('post/<int:pk>/like/', views.like_post_api, name='like_post_api'),
    path('profile/<str:username>/follow/', views.toggle_follow_api, name='toggle_follow_api'),
    path('post/<int:pk>/comment/add/', views.add_comment_api, name='add_comment_api'),
    path('comment/<int:pk>/delete/', views.delete_comment_api, name='delete_comment_api'),
]
