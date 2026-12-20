from django.urls import path
from django.views import View

from catalog.apps import CatalogConfig
from catalog.views import ProductsListView, ProductsDetailView, ProductCreateView, ProductUpdateView, \
    ProductDeleteView, ContactTemplateView
from django.conf.urls.static import static
from django.conf import settings

app_name = CatalogConfig.name


urlpatterns = [
    path('', ProductsListView.as_view(), name='product_list'),
    path('contacts/', ContactTemplateView.as_view(), name='contacts'),
    path('products/<int:pk>/', ProductsDetailView.as_view(), name='product_detail'),
    path('products/<int:pk>/update', ProductUpdateView.as_view(), name='product_update'),
    path('products/<int:pk>/delete', ProductDeleteView.as_view(), name='product_delete'),
    path('products/create/', ProductCreateView.as_view(), name='product_create'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
