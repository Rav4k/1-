from django import forms

class NewsForm(forms.Form):
    title = forms.CharField(max_length=100, label="Заголовок", widget=forms.TextInput(attrs={'class': 'form-control'}))
    summary = forms.CharField(max_length=200, label="Краткое описание", widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 2}))
    content = forms.CharField(label="Текст новости", widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}))