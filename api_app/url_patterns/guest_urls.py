from django.urls import path
from api_app.views.guest_views import (
    GuestListCreate, GuestRetrieveUpdateDestroy
)

urlpatterns = [
    path('guests/', GuestListCreate.as_view(), name='guest-list-create'),
    path('guests/<int:pk>/', GuestRetrieveUpdateDestroy.as_view(), name='guest-retrieve-update-destroy'),
]
