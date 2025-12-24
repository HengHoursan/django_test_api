from django.urls import path, include
from api_app.url_patterns import check_in_urls, guest_urls, room_urls

urlpatterns = [
    path('', include(guest_urls)),
    path('', include(room_urls)),
    path('', include(check_in_urls)),
]