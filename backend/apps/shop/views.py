from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from django.shortcuts import get_object_or_404
from django.conf import settings

# For Elasticsearch search
from django_elasticsearch_dsl.registries import registry
from elasticsearch import Elasticsearch

es = Elasticsearch(hosts=[settings.ELASTICSEARCH_DSL['default']['hosts']])


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer

    @action(detail=False, methods=['get'], url_path='search')
    def search(self, request):
        q = request.query_params.get('q', '')
        if not q:
            return Response({'results': []})

        body = {
            'query': {
                'multi_match': {
                    'query': q,
                    'fields': ['title^3', 'description']
                }
            }
        }
        res = es.search(index='products', body=body)
        hits = res.get('hits', {}).get('hits', [])
        ids = [h['_source']['id'] for h in hits]
        products = Product.objects.filter(id__in=ids)
        serializer = self.get_serializer(products, many=True)
        return Response({'results': serializer.data})