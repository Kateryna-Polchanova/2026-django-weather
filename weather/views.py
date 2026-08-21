import requests
import os
from dotenv import load_dotenv
from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.shortcuts import render
from .models import SearchHistory
from .forms import RegisterForm


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'weather/register.html',
                  {'form': form}
                  )


@login_required
def home_view(request):
    weather_data = None
    error_message = None

    if request.method == 'POST':
        city = request.POST.get('city')

        url = (
            f'https://api.openweathermap.org/data/2.5/weather?'
            f'q={city}&appid={API_KEY}&units=metric'
        )

        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            weather_data = {
                'city': city,
                'temperature': data['main']['temp'],
                'humidity': data['main']['humidity'],
                'description': data['weather'][0]['description'],
            }

            SearchHistory.objects.create(
                user=request.user,
                city=city,
                temperature=weather_data['temperature'],
                humidity=weather_data['humidity'],
                description=weather_data['description']
            )

        else:
            error_message = 'City not found. Please try again.'
    history = SearchHistory.objects.filter(user=request.user).order_by('-searched_at')

    context = {
                'weather_data': weather_data,
                'error_message': error_message,
                'history': history,
            }
    return render(request, 'weather/home.html', context)

@login_required
def history_view(request):
    history = SearchHistory.objects.filter(user=request.user).order_by('-searched_at')

    return render(request, 'weather/history.html', {'history': history})
