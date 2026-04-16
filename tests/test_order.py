import pytest

from order.serializers.order_serializer import OrderSerializer
from order.factories import OrderFactory
from product.factories import ProductFactory

@pytest.mark.django_db
def test_create_order():
    order = OrderFactory()

    assert order.id is not None
    assert order.user is not None

@pytest.mark.django_db
def test_order_serializer():
    product1 = ProductFactory(price=100)
    product2 = ProductFactory(price=50)
    order = OrderFactory(product=[product1, product2])

    serializer = OrderSerializer(order)

    assert 'product' in serializer.data
    assert 'total' in serializer.data
    assert serializer.data['total'] == 150
