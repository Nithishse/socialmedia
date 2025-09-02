from django import forms

# Add your form classes here
class PostForm(forms.Form):
    content = forms.CharField(widget=forms.Textarea)