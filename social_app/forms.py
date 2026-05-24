from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile, Post, Comment

class SignUpForm(UserCreationForm):
    """
    Form for user registration.
    Extends the default UserCreationForm to include and validate an email field.
    """
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Email Address',
            'class': 'form-input'
        })
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email',)

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("A user with this email address already exists.")
        return email

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add CSS classes dynamically to existing inputs
        for field_name, field in self.fields.items():
            if field_name != 'email':
                field.widget.attrs['class'] = 'form-input'
                field.widget.attrs['placeholder'] = field.label


class ProfileForm(forms.ModelForm):
    """
    Form for editing user profiles (bio and avatar picture).
    """
    class Meta:
        model = Profile
        fields = ['bio', 'profile_pic']
        widgets = {
            'bio': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Write your bio here...',
                'class': 'form-input'
            }),
            'profile_pic': forms.FileInput(attrs={
                'class': 'file-input',
                'accept': 'image/*',
                'id': 'avatar-upload-input'
            })
        }


class PostForm(forms.ModelForm):
    """
    Form for creating or editing a post.
    """
    class Meta:
        model = Post
        fields = ['caption', 'image']
        widgets = {
            'caption': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': "What's on your mind? Share your thoughts...",
                'class': 'form-input',
                'id': 'post-caption-input'
            }),
            'image': forms.FileInput(attrs={
                'class': 'file-input',
                'accept': 'image/*',
                'id': 'post-image-input'
            })
        }


class CommentForm(forms.ModelForm):
    """
    Form for creating a comment on a post.
    """
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.TextInput(attrs={
                'placeholder': 'Add a comment...',
                'class': 'comment-input',
                'autocomplete': 'off'
            })
        }
