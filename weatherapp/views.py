import requests
from django.shortcuts import render
from django.conf import settings
import urllib.parse

def weather_dashboard(request):
    context = {}
    weather_data = []
    
    # Collect all city inputs
    city_inputs = []
    for key, value in request.GET.items():
        if key.startswith('city_') and value.strip():
            city_inputs.append(value.strip())
    
    if city_inputs:
        api_key = '1328cfbd14242abd20c3654a7b0827e5'  # Your actual key
        
        for city in city_inputs[:5]:  # Limit to 5 cities
            try:
                encoded_city = urllib.parse.quote(city)
                url = f'https://api.openweathermap.org/data/2.5/weather?q={encoded_city}&appid={api_key}&units=metric'
                
                response = requests.get(url, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    weather_data.append({
                        'city': data['name'],
                        'country': data['sys']['country'],
                        'temp': round(data['main']['temp']),
                        'feels_like': round(data['main']['feels_like']),
                        'humidity': data['main']['humidity'],
                        'description': data['weather'][0]['description'].title(),
                        'icon': data['weather'][0]['icon'],
                        'wind_speed': data['wind']['speed'],
                    })
                else:
                    weather_data.append({
                        'city': city,
                        'error': 'City not found'
                    })
            except Exception as e:
                weather_data.append({
                    'city': city,
                    'error': 'Error fetching data'
                })
        
        context['weather_data'] = weather_data
    
    return render(request, 'weatherapp/dashboard.html', context)