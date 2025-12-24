from django.urls import path
from api_app.views.room_views import (
    RoomListCreate, RoomRetrieveUpdateDestroy
)

urlpatterns = [
    path('rooms/', RoomListCreate.as_view(), name='room-list-create'),
    path('rooms/<int:pk>/', RoomRetrieveUpdateDestroy.as_view(), name='room-retrieve-update-destroy'),
]
