import graphene
from graphene_django import DjangoObjectType #DjangoObjectType is a class provided by the graphene-django library that allows you to create GraphQL types based on Django models
from dashboard.models import Product

class ProductType(DjangoObjectType):
    class Meta:
        model = Product #assign the Product model to the ProductType that django will use to generate the GraphQL schema
        fields = ("id", "name", "price", "stock") #the fields that will be exposed in the GraphQL API