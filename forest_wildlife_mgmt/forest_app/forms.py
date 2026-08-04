from django import forms
from .models import Animal
from .models import ForestZone
from .models import Ranger, ConservationActivity

class CSVImportForm(forms.Form):
    file = forms.FileField(label="Upload CSV File")

class AnimalForm(forms.ModelForm):
    class Meta:
        model = Animal
        fields = ['name', 'species', 'zone', 'conservation_status']

class ForestZoneForm(forms.ModelForm):
    class Meta:
        model = ForestZone
        fields = ['name', 'latitude', 'longitude']


class RangerForm(forms.ModelForm):
    class Meta:
        model = Ranger
        fields = ['name', 'ranger_id', 'phone', 'zone']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'ranger_id': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'zone': forms.Select(attrs={'class': 'form-control'}),
        }

class ConservationActivityForm(forms.ModelForm):
    class Meta:
        model = ConservationActivity
        fields = ['activity_name', 'description', 'conservation_status']
        widgets = {
            'activity_name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'conservation_status': forms.Select(attrs={'class': 'form-control'}),
        }