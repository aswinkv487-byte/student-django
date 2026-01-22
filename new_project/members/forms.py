from django import forms
 
class StudentForm(forms.Form):

    name=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control"}))

    standard=forms.IntegerField(widget=forms.NumberInput(attrs={"class":"form-control"}))

    division=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control"}))

    mark=forms.IntegerField(widget=forms.NumberInput(attrs={"class":"form-control"}))

    school=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control"}))

    grade=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control"}))