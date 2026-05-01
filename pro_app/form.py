from django import forms
from .models import task
class modelform(forms.ModelForm):
    class Meta:
        model = task
        fields = ['title','priority']
        labels = {
            'title': 'Task Title',
            'priority': 'Task Priority',
        }
        widgets={
            'title': forms.TextInput(attrs={'class':"title rounded-[10px] h-[30px]"}),
            'priority': forms.NumberInput(attrs={'class': "priority rounded-[10px]  h-[30px]"}),
        }