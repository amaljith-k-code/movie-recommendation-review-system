from django import forms
from django.contrib.auth.models import User

from .models import Cinema, CustomUser, Review, ReviewComment


class CinemaForm(forms.ModelForm):
    class Meta:
        model = Cinema
        exclude = ['user']


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email']


class CustomUserForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['profile_pic']


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['title', 'review_text', 'rating']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Review title'
            }),
            'review_text': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your movie review...',
                'rows': 5
            }),
            'rating': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 10,
                'placeholder': 'Rating out of 10'
            }),
        }


class ReviewCommentForm(forms.ModelForm):
    class Meta:
        model = ReviewComment
        fields = ['comment']

        widgets = {
            'comment': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Comment on this review...'
            }),
        }