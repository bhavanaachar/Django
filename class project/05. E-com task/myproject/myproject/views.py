
from django.shortcuts import render


def home(request):

    categories = [
        'Fashion',
        'Healthcare',
        'Accessories',
        'Footwear',
        'Electronics'
    ]

    return render(request, 'home.html', {
        'categories': categories
    })


def category(request, c):

    if c == 'Fashion':
        subcategories = ["Men's", "Women's", 'Kids']

    elif c == 'Healthcare':
        subcategories = ['Skin Care', 'Medicines', 'Tablets']

    elif c == 'Accessories':
        subcategories = ['Keychains', 'Handbags', 'Watches']

    elif c == 'Footwear':
        subcategories = ['Shoes', 'Sandals', 'Sports Shoes']

    elif c == 'Electronics':
        subcategories = ['Mobiles', 'Laptops', 'Home Appliances']

    else:
        subcategories = []

    return render(request, 'category.html', {
        'category': c,
        'subcategories': subcategories
    })


def subcategory(request, c):

    if c == "Men's":
        return render(request, 'mens.html')

    elif c == "Women's":
        return render(request, 'womens.html')

    elif c == 'Kids':
        return render(request, 'kids.html')

    elif c == 'Skin Care':
        return render(request, 'skincare.html')

    elif c == 'Medicines':
        return render(request, 'medicines.html')

    elif c == 'Tablets':
        return render(request, 'tablets.html')

    elif c == 'Keychains':
        return render(request, 'keychains.html')

    elif c == 'Handbags':
        return render(request, 'handbags.html')

    elif c == 'Watches':
        return render(request, 'watches.html')

    elif c == 'Shoes':
        return render(request, 'shoes.html')

    elif c == 'Sandals':
        return render(request, 'sandals.html')

    elif c == 'Sports Shoes':
        return render(request, 'sports_shoes.html')

    elif c == 'Mobiles':
        return render(request, 'mobiles.html')

    elif c == 'Laptops':
        return render(request, 'laptops.html')

    elif c == 'Home Appliances':
        return render(request, 'home_appliances.html')

    else:
        return render(request, 'home.html')
