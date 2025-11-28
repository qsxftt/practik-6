from django.shortcuts import render

def book_detail(request):
    book = {
        'title': 'Мастер и Маргарита',
        'author': 'Михаил Булгаков',
        'publication_year': 1967,
        'isbn': '978-5-699-12014-7',
        'description': '''Роман «Мастер и Маргарита» – самое известное и любимое произведение Михаила Булгакова. 
                        История о дьяволе, посетившем Москву 1930-х годов, о любви и творчестве, о добре и зле, 
                        которая остается актуальной во все времена.''',
        'genre': 'Роман',
        'pages': 480,
        'publisher': 'Эксмо'
    }
    
    return render(request, 'catalog/book_detail.html', {'book': book})