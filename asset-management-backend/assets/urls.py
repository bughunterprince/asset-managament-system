from django.urls import path
from .views import protected_view, asset_list_create, asset_detail, user_assets, admin_all_assets

urlpatterns = [
    path('protected/', protected_view, name='protected'),
    path('assets/', asset_list_create, name='asset-list-create'),
    path('assets/<int:pk>/', asset_detail, name='asset-detail'),
    path('my-assets/', user_assets, name='user-assets'),
    path('admin/all-assets/', admin_all_assets, name='admin-all-assets'),
]
