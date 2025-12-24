from django.urls import path
from api_app.views.check_in_views import (
    CheckInListCreate, CheckInRetrieveUpdateDestroy
)

urlpatterns = [
    path('checkins/', CheckInListCreate.as_view(), name='checkin-list-create'),
    path('checkins/<int:pk>/', CheckInRetrieveUpdateDestroy.as_view(), name='checkin-retrieve-update-destroy'),
]
