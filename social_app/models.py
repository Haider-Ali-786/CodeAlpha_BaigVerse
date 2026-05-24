from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    """
    Profile model extending the default Django User model.
    Stores bio, profile picture, and provides helper properties for counts.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, max_length=500)
    profile_pic = models.ImageField(upload_to='profile_pics/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s profile"

    @property
    def get_avatar_url(self):
        """
        Returns the profile picture URL if uploaded, otherwise returns the default avatar static path.
        """
        if self.profile_pic and hasattr(self.profile_pic, 'url'):
            try:
                return self.profile_pic.url
            except ValueError:
                pass
        return '/static/images/default_avatar.png'

    @property
    def followers_count(self):
        """Returns the number of followers."""
        return Follow.objects.filter(following=self.user).count()

    @property
    def following_count(self):
        """Returns the number of users this user is following."""
        return Follow.objects.filter(follower=self.user).count()

# Django signals to automatically create and update a Profile when a User is created
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if not hasattr(instance, 'profile'):
        Profile.objects.create(user=instance)
    instance.profile.save()


class Post(models.Model):
    """
    Post model storing the author, caption, post image, and timestamps.
    """
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    image = models.ImageField(upload_to='post_images/', blank=True, null=True)
    caption = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Post by {self.author.username} at {self.created_at}"

    @property
    def total_likes(self):
        """Returns the total number of likes."""
        return self.likes.count()


class Comment(models.Model):
    """
    Comment model allowing users to leave replies on posts.
    """
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Comment by {self.author.username} on post {self.post.id}"


class Like(models.Model):
    """
    Like model tracking which users liked which posts.
    """
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('post', 'user')

    def __str__(self):
        return f"{self.user.username} liked post {self.post.id}"


class Follow(models.Model):
    """
    Follow model mapping user followers and following relations.
    """
    follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    following = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('follower', 'following')

    def __str__(self):
        return f"{self.follower.username} followed {self.following.username}"
