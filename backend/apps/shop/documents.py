from django_elasticsearch_dsl import Document, Index, fields
from django_elasticsearch_dsl.registries import registry
from .models import Product

products_index = Index('products')
products_index.settings(
    number_of_shards=1,
    number_of_replicas=0
)

@registry.register_document
@products_index.document
class ProductDocument(Document):
    id = fields.IntegerField()
    title = fields.TextField(
        fields={'raw': fields.KeywordField()}
    )
    description = fields.TextField()
    price = fields.FloatField()
    category = fields.ObjectField(properties={
        'id': fields.IntegerField(),
        'title': fields.TextField(),
    })

    class Django:
        model = Product
        fields = []