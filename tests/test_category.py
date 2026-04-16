import pytest

from product.models import Category
from product.serializers.category_serializer import CategorySerializer

@pytest.mark.django_db
def test_create_category():
    category = Category.objects.create(
        title='Ficção Científica',
        slug='ficcao-cientifica',
        description='Livros de ficção científica',
        active=True
    )

    assert category.title == 'Ficção Científica'
    assert category.slug == 'ficcao-cientifica'
    assert category.active is True
    assert category.id is not None

@pytest.mark.django_db
def test_category_serializer():
    data = {
        'title': 'Aventura',
        'slug': 'aventura',
        'description': 'Livros de aventura',
        'active': True
    }

    serializer = CategorySerializer(data=data)
    assert serializer.is_valid(), f"Erros: {serializer.errors}"

    category = serializer.save()
    assert category.title == data['title']
    assert category.slug == data['slug']
