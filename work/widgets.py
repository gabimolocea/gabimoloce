from django import forms


class ColorPickerWidget(forms.TextInput):
    """A color picker widget for Wagtail using HTML5 input[type=color]"""
    
    input_type = 'color'
    
    def __init__(self, attrs=None):
        default_attrs = {
            'style': 'width: 80px; height: 40px; border: 1px solid #ccc; cursor: pointer;'
        }
        if attrs:
            default_attrs.update(attrs)
        super().__init__(attrs=default_attrs)
