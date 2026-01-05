from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api_app.views import GuestViewSet, RoomViewSet, CheckInViewSet

router = DefaultRouter()
router.register(r'guests', GuestViewSet)
router.register(r'rooms', RoomViewSet)
router.register(r'checkins', CheckInViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
