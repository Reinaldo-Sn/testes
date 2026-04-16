import pytest

from product.models import Product
from product.serializers.product_serializer import ProductSerializer

@pytest.mark.django_db
def test_create_product():
    product = Product.objects.create(
        title='Clean Code',
        description='Boas práticas de programação',
        price=90,
        active=True
    )

    assert product.title == 'Clean Code'
    assert product.price == 90
    assert product.active is True
    assert product.id is not None

@pytest.mark.django_db
def test_product_serializer():
    data = {
        'title': 'Fluent Python',
        'description': 'Python avançado',
        'price': 120,
        'active': True
    }

    serializer = ProductSerializer(data=data)
    assert serializer.is_valid(), f"Erros: {serializer.errors}"

    product = serializer.save()
    assert product.title == data['title']
    assert product.price == data['price']
