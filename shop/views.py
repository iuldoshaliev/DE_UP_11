from pathlib import Path

from django.conf import settings
from django.shortcuts import render

from .models import Product


def main_view(request):
    products = Product.objects.select_related(
        'category',
        'subcategory',
        'manufacturer'
    ).prefetch_related('stock_items').order_by('id')

    static_folder = Path(settings.BASE_DIR) / 'static'

    for product in products:
        image_name = Path(product.image or '').name
        image_path = static_folder / image_name
        products_folder_image = static_folder / 'products' / image_name

        if image_name and image_path.is_file():
            product.image_path = image_name
        elif image_name and products_folder_image.is_file():
            product.image_path = 'products/' + image_name
        else:
            product.image_path = 'picture.png'

    return render(request, 'shop/main.html', {'products': products})
