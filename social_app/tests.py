from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Profile, Post, Comment, Like, Follow

class SocialAppTests(TestCase):
    """
    Test suite for checking core functionalities of the Social Media application.
    """
    def setUp(self):
        # Create test users
        self.user_a = User.objects.create_user(username='usera', password='password123', email='usera@test.com')
        self.user_b = User.objects.create_user(username='userb', password='password123', email='userb@test.com')
        
    def test_profile_creation_signal(self):
        """Verify profile is automatically created when a User is created."""
        self.assertIsNotNone(self.user_a.profile)
        self.assertEqual(self.user_a.profile.get_avatar_url, '/static/images/default_avatar.png')
        self.assertEqual(self.user_a.profile.followers_count, 0)

    def test_post_creation(self):
        """Verify post creation and author association."""
        post = Post.objects.create(author=self.user_a, caption="This is a test post!")
        self.assertEqual(post.author, self.user_a)
        self.assertEqual(self.user_a.posts.count(), 1)
        self.assertEqual(post.total_likes, 0)

    def test_like_system(self):
        """Verify post liking/unliking and total likes counts."""
        post = Post.objects.create(author=self.user_a, caption="Liking this!")
        
        # Like
        like = Like.objects.create(post=post, user=self.user_b)
        self.assertEqual(post.total_likes, 1)
        self.assertEqual(Like.objects.filter(post=post, user=self.user_b).count(), 1)
        
        # Unlike
        like.delete()
        self.assertEqual(post.total_likes, 0)

    def test_follow_system(self):
        """Verify follow mapping and followers/following counts."""
        # A follows B
        follow = Follow.objects.create(follower=self.user_a, following=self.user_b)
        
        self.assertEqual(self.user_a.profile.following_count, 1)
        self.assertEqual(self.user_b.profile.followers_count, 1)
        self.assertTrue(Follow.objects.filter(follower=self.user_a, following=self.user_b).exists())
        
        # Unfollow
        follow.delete()
        self.assertEqual(self.user_a.profile.following_count, 0)
        self.assertEqual(self.user_b.profile.followers_count, 0)

    def test_comment_system(self):
        """Verify adding comments on posts."""
        post = Post.objects.create(author=self.user_a, caption="Let's comment here!")
        comment = Comment.objects.create(post=post, author=self.user_b, content="Nice post!")
        
        self.assertEqual(post.comments.count(), 1)
        self.assertEqual(comment.author, self.user_b)
        self.assertEqual(comment.content, "Nice post!")

    def test_anonymous_user_redirect(self):
        """Verify anonymous user is redirected to login for secure pages."""
        response = self.client.get(reverse('feed'))
        self.assertEqual(response.status_code, 302) # Redirect to login page
        self.assertIn(reverse('login'), response.url)
