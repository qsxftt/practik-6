import requests
from django.shortcuts import render

def index(request):
    breeds = get_breed_list()
    images = []
    
    if request.method == 'POST':
        selected_breeds = request.POST.get('breeds', '').split(',')
        images = get_dog_images(selected_breeds)
    
    return render(request, 'index.html', {
        'breeds': breeds,
        'images': images
    })

def get_breed_list():
    response = requests.get('https://dog.ceo/api/breeds/list/all')
    if response.status_code == 200:
        breeds_data = response.json()['message']
        return [breed for breed in breeds_data.keys()]
    return []

def get_dog_images(breeds):
    images = []
    for breed in breeds:
        breed = breed.strip().lower()
        response = requests.get(f'https://dog.ceo/api/breed/{breed}/images/random')
        if response.status_code == 200:
            images.append({
                'breed': breed,
                'url': response.json()['message']
            })
    return images