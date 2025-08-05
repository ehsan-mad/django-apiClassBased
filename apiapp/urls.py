from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    # path('items/', views.item_list, name='item-list'),
    # path('items/<int:pk>/', views.item_detail, name='item-detail'),

    path('items/', views.ItemListCreateView.as_view(), name='item-list'),
    path('items/<int:pk>/', views.ItemDetailView.as_view(), name='item-detail'),

     # SubCategory URLs
    path('subcategories/', views.SubCategoryListCreateView.as_view(), name='subcategory-list-create'),
    path('subcategories/<int:pk>/', views.SubCategoryDetailView.as_view(), name='subcategory-detail'),

    path('api-auth/', include('rest_framework.urls')),  # For browsable API authentication

]