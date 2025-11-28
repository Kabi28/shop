from django.urls import path,include
from .views import ListView
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('products',ListView,'list')

urlpatterns = [
    path('',include(router.urls))
]