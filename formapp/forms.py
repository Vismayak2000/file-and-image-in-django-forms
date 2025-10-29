from django import forms
from .models import UploadFile

class UploadForm(forms.ModelForm):
    class Meta:
        model = UploadFile
        fields = ['title', 'file', 'image','event_date', 'event_time', 'duration']
        
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'event_time': forms.TimeInput(attrs={'type': 'time'}),
            'duration': forms.TextInput(attrs={'placeholder': 'e.g. 01:30:00 for 1 hr 30 min'}),
        }
