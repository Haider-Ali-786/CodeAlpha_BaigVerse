from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db.models import Q

from .models import Profile, Post, Comment, Like, Follow
from .forms import SignUpForm, ProfileForm, PostForm, CommentForm

def signup_view(request):
    """
    Handles user signup.
    Redirects authenticated users to the feed.
    """
    if request.user.is_authenticated:
        return redirect('feed')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome to the community, {user.username}!")
            return redirect('feed')
        else:
            messages.error(request, "Registration failed. Please correct the errors below.")
    else:
        form = SignUpForm()
    
    return render(request, 'social_app/signup.html', {'form': form})


def login_view(request):
    """
    Handles user login.
    """
    if request.user.is_authenticated:
        return redirect('feed')
        
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect('feed')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
        
    return render(request, 'social_app/login.html', {'form': form})


def logout_view(request):
    """
    Handles user logout.
    """
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


@login_required
def feed_view(request):
    """
    Main feed view. Handles post creation and displays feed posts.
    """
    if request.method == 'POST':
        post_form = PostForm(request.POST, request.FILES)
        if post_form.is_valid():
            post = post_form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Your post was published!")
            return redirect('feed')
    else:
        post_form = PostForm()
        
    # Get users that current user follows
    following_ids = Follow.objects.filter(follower=request.user).values_list('following_id', flat=True)
    
    # Get posts from followed users + own posts
    feed_posts = Post.objects.filter(
        Q(author_id__in=following_ids) | Q(author=request.user)
    ).distinct().order_by('-created_at')
    
    # Fallback to explore/all posts if feed is empty
    is_explore = False
    if not feed_posts.exists():
        feed_posts = Post.objects.all().order_by('-created_at')
        is_explore = True

    # Identify liked posts for current user in current queryset
    liked_post_ids = Like.objects.filter(user=request.user, post__in=feed_posts).values_list('post_id', flat=True)
    
    # User suggestions (exclude self and currently followed users)
    suggested_users = User.objects.exclude(
        Q(id=request.user.id) | Q(id__in=following_ids)
    )[:5]
    
    context = {
        'post_form': post_form,
        'posts': feed_posts,
        'liked_post_ids': set(liked_post_ids),
        'suggested_users': suggested_users,
        'is_explore': is_explore
    }
    return render(request, 'social_app/feed.html', context)


@login_required
def profile_view(request, username):
    """
    Displays a user profile with counts, follow status, and posts grid.
    """
    profile_user = get_object_or_404(User, username=username)
    profile_posts = Post.objects.filter(author=profile_user).order_by('-created_at')
    
    # Check if the logged-in user follows this user
    is_following = Follow.objects.filter(follower=request.user, following=profile_user).exists()
    
    # Check which posts the current user has liked
    liked_post_ids = Like.objects.filter(user=request.user, post__in=profile_posts).values_list('post_id', flat=True)
    
    context = {
        'profile_user': profile_user,
        'posts': profile_posts,
        'is_following': is_following,
        'liked_post_ids': set(liked_post_ids),
    }
    return render(request, 'social_app/profile.html', context)


@login_required
def edit_profile_view(request):
    """
    Handles updating profile bio and profile picture.
    """
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)
        
    return render(request, 'social_app/edit_profile.html', {'form': form})


@login_required
def post_detail_view(request, pk):
    """
    Displays single post detail, comments, and form to add comment.
    """
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all()
    comment_form = CommentForm()
    
    is_liked = Like.objects.filter(user=request.user, post=post).exists()
    
    context = {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'is_liked': is_liked,
    }
    return render(request, 'social_app/post_detail.html', context)


@login_required
def edit_post_view(request, pk):
    """
    Allows user to edit their own post's caption.
    """
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        return HttpResponseForbidden("You can only edit your own posts.")
        
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post updated successfully.")
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
        
    return render(request, 'social_app/edit_post.html', {'form': form, 'post': post})


@login_required
def delete_post_view(request, pk):
    """
    Allows user to delete their own post.
    """
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        return HttpResponseForbidden("You can only delete your own posts.")
        
    if request.method == 'POST':
        post.delete()
        messages.success(request, "Post deleted successfully.")
        return redirect('feed')
        
    return render(request, 'social_app/post_confirm_delete.html', {'post': post})


# --- AJAX / API Views ---

@login_required
@require_POST
def like_post_api(request, pk):
    """
    Endpoint for toggling post likes.
    """
    post = get_object_or_404(Post, pk=pk)
    like_query = Like.objects.filter(user=request.user, post=post)
    
    if like_query.exists():
        like_query.delete()
        liked = False
    else:
        Like.objects.create(user=request.user, post=post)
        liked = True
        
    return JsonResponse({
        'success': True,
        'liked': liked,
        'likes_count': post.total_likes
    })


@login_required
@require_POST
def toggle_follow_api(request, username):
    """
    Endpoint for toggling user follow status.
    """
    user_to_follow = get_object_or_404(User, username=username)
    if user_to_follow == request.user:
        return JsonResponse({'success': False, 'error': 'You cannot follow yourself.'}, status=400)
        
    follow_query = Follow.objects.filter(follower=request.user, following=user_to_follow)
    
    if follow_query.exists():
        follow_query.delete()
        following = False
    else:
        Follow.objects.create(follower=request.user, following=user_to_follow)
        following = True
        
    return JsonResponse({
        'success': True,
        'following': following,
        'followers_count': user_to_follow.followers.count(),
        'following_count': user_to_follow.following.count()
    })


@login_required
@require_POST
def add_comment_api(request, pk):
    """
    Endpoint for creating comments dynamically (AJAX).
    """
    post = get_object_or_404(Post, pk=pk)
    content = request.POST.get('content', '').strip()
    
    if not content:
        return JsonResponse({'success': False, 'error': 'Comment content cannot be empty.'}, status=400)
        
    comment = Comment.objects.create(
        post=post,
        author=request.user,
        content=content
    )
    
    return JsonResponse({
        'success': True,
        'comment_id': comment.id,
        'author': comment.author.username,
        'avatar_url': comment.author.profile.get_avatar_url,
        'content': comment.content,
        'created_at': 'Just now',
        'can_delete': True # Creator can always delete
    })


@login_required
@require_POST
def delete_comment_api(request, pk):
    """
    Endpoint for deleting comments dynamically.
    Allows deletion by either the comment author or the post author.
    """
    comment = get_object_or_404(Comment, pk=pk)
    
    if comment.author == request.user or comment.post.author == request.user:
        comment.delete()
        return JsonResponse({'success': True})
        
    return JsonResponse({'success': False, 'error': 'You do not have permission to delete this comment.'}, status=403)
