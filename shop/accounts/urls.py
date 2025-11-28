from django.urls import path,include
from .views import CustomerViewset
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('auth',CustomerViewset,'customer')

urlpatterns = [
    path('',include(router.urls))
]