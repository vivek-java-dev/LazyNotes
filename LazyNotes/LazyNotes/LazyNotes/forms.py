from django import forms
from crispy_forms.layout import Layout,Div,Submit
from crispy_forms.helper import FormHelper

class YoutubeLinkForm(forms.Form):
    YTlink = forms.CharField(label='', widget=forms.TextInput(attrs={'placeholder': 'Youtube Link'}))

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.helper = FormHelper()
        self.helper.form_class = ""
        self.helper.form_action = ""
        self.helper.layout = Layout(
            Div(
                Div('YTlink',css_class="  min-w-[84px] max-w-[780px] border-none h-10",css_id="YTlink"),
            ),
            Submit('submit','Submit',css_class="px-20  flex min-w-[84px] max-w-[380px] cursor-pointer items-center justify-center overflow-hidden rounded-xl h-10 bg-[#5ea5ed] text-[#fff] text-sm font-bold leading-normal tracking-[0.015em]")

        )