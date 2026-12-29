from django.shortcuts import render

movie_data = [
    {
        'id': 1,
        'name': 'jailer-2',
        'image': 'images/jailer.png',
        'genre': 'Action',
        'language': 'Tamil',
        'rating': 8.8,
        'release': 2026,
        'top': True
    },

    {
        'id': 2,
        'name': 'salaar',
        'image': 'images/salaar.png',
        'genre': 'Action',
        'language': 'Telugu',
        'rating': 9.5,
        'release': 2024,
        'top': True
    },

    {
        'id': 3,
        'name': 'KGF-3',
        'image': 'images/kgf.png',
        'genre': 'Action',
        'language': 'Kannada',
        'rating': '9.2',
        'release': 2025,
        'top': True
    },

    {
        'id': 4,
        'name': 'Kantara',
        'image': 'images/kantara.png',
        'genre': 'Drama',
        'language': 'Kannada',
        'rating': 8,
        'release': 2023,
        'top': False
    },

    {
        'id': 5,
        'name': 'Doomsday',
        'image': 'images/doomsday.png',
        'genre': 'Sci-fi',
        'language': 'Hindi',
        'rating': 7.0,
        'release': 2026,
        'top': True
    },

    {
        'id': 6,
        'name': 'Spiderman-Brand new day',
        'image': 'images/spiderman.png',
        'genre': 'Drama',
        'language': 'English',
        'rating': 9.5,
        'release': 2026,
        'top': True
    },

    {

        'id': 7,
        'name': '3 Idiots',
        'image': 'images/3.png',
        'genre': 'Comedy',
        'language': 'English',
        'rating': 9.5,
        'release': 2026,
        'top': True
    },

    {
        'id': 8,
        'name': 'backrooms',
        'image': 'images/b.png',
        'genre': 'Horror',
        'language': 'English',
        'rating': 9.5,
        'release': 2026,
        'top': True
    },

    {
        'id': 9,
        'name': 'Su from So',
        'image': 'images/su.png',
        'genre': 'Comedy',
        'language': 'Kannada',
        'rating': 9.5,
        'release': 2025,
        'top': True
    },

    {
        'id': 10,
        'name': 'Finding Emily',
        'image': 'images/fe.png',
        'genre': 'Comedy',
        'language': 'English',
        'rating': 6.8,
        'release': 2026,
        'top': False
    },

    {
        'id': 11,
        'name': 'The Conjuring',
        'image': 'images/c.png',
        'genre': 'Horror',
        'language': 'English',
        'rating': 7.5,
        'release': 2013,
        'top': True
    },

    {
        'id': 12,
        'name': 'Hail Mary',
        'image': 'images/hm.png',
        'genre': 'Sci-fi',
        'language': 'English',
        'rating': 8.2,
        'release': 2026,
        'top': True
    }  
]


from django.shortcuts import render

# Display Top Movies

def home(request):

    m = [i for i in movie_data if i['top'] == True]

    return render(request, 'home.html', {'movies': m})


# Display All Movies

def all_movies(request):

    m = movie_data

    return render(request, 'all_movies.html', {'movies': m})


# Display Movies Based on Genre

def genre(request, c):

    m = [i for i in movie_data if i['genre'] == c]

    return render(request, 'genre.html', {
        'movies': m,
        'g': c
    })


# Display Individual Movie Details

def movie_details(request, name):

    movie = [i for i in movie_data if i['name'] == name]

    if not movie:
        return render(request, 'view_details.html', {
            'movies': None
        })

    return render(request, 'view_details.html', {
        'movies': movie[0]
    })

# Display About page

def about(request):

     return render(request, 'about.html')
