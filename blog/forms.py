from django import forms
from django.forms import ModelForm, TextInput, Select, CheckboxSelectMultiple
from django_ckeditor_5.widgets import CKEditor5Widget
from .models import Post

class PostForm(ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'created_by', 'content', 'thumbnail', 'tag']
        labels = {
            'title': 'Title',
            'created_by': 'Created by',
            'content': 'Content',
            'thumbnail': 'Thumbnail',
            'tag': 'Tag',
        }
        widgets = {
            'title': TextInput(
                attrs={
                    'placeholder': '...',
                    'maxlength': 255,
                    'class': 'form-title',
                }
            ),
            'created_by': Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'content': CKEditor5Widget(
                config_name='default',
            ),
            'tag': CheckboxSelectMultiple(
                attrs={
                    'class': 'form-tag',
                }
            )
        }

    new_tag = forms.CharField(
                    label = 'New Tag',
                    required = False,
                    widget = TextInput(
                        attrs={
                            'placeholder': 'Enter new tag',
                            'class': 'form-new-tag',
                        }
                    )
                )
