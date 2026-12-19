import graphene

from dashboard.models import Product
from .types import ProductType


class Query(graphene.ObjectType):

    products = graphene.List(ProductType)

    def resolve_products(root, info):
        return Product.objects.all()