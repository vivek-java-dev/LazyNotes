from django.shortcuts import render
from .forms import YoutubeLinkForm


def home(request):
    form = YoutubeLinkForm()
    return render(request, 'base.html', {'form': form})



