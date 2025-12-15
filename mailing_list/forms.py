from django import forms
from .models import Receiver, Message, MailingList


class ReceiverForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        standart_attr = {'style': 'width: 500px', 'class': 'form-field'}
        for field_name, field in self.fields.items():
            if isinstance(field.widget, (forms.TextInput, forms.Textarea, forms.NumberInput)):
                field.widget.attrs.update(standart_attr)

    class Meta:
        model = Receiver
        fields = ['name', 'email', 'information']
        widgets = {'information': forms.Textarea(attrs={'rows': 3}), }


class MessageForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        standart_attr = {'style': 'width: 500px', 'class': 'form-field'}
        for field_name, field in self.fields.items():
            if isinstance(field.widget, (forms.TextInput, forms.Textarea, forms.NumberInput)):
                field.widget.attrs.update(standart_attr)

    class Meta:
        model = Message
        fields = ['topic', 'content']
        widgets = {'content': forms.Textarea(attrs={'rows': 5}), }


class MailingListForm(forms.ModelForm):
    class Meta:
        model = MailingList
        fields = ['name', 'message', 'receivers']
        widgets = {'receivers': forms.CheckboxSelectMultiple(), }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        standart_attr = {'style': 'width: 500px', 'class': 'form-field'}
        for field_name, field in self.fields.items():
            if isinstance(field.widget, (forms.TextInput, forms.Textarea, forms.NumberInput)):
                field.widget.attrs.update(standart_attr)
        if self.user:
            self.fields['receivers'].queryset = Receiver.objects.filter(owner=self.user)
            self.fields['message'].queryset = Message.objects.filter(owner=self.user)
