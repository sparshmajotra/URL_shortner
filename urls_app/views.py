from django.shortcuts import render, redirect, get_object_or_404
from .models import URL
from .utils import generate_short_code

def home(request):
    if request.method == 'POST':
        original_url = request.POST.get('original_url')

        short_code = generate_short_code()

        url = URL.objects.create(
            original_url=original_url,
            short_code=short_code
        )

        short_url = request.build_absolute_uri('/') + url.short_code

        return render(request, 'home.html', {'short_url': short_url})

    return render(request, 'home.html')


def redirect_url(request, code):
    url = get_object_or_404(URL, short_code=code)
    return redirect(url.original_url)