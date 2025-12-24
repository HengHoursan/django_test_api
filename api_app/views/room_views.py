from rest_framework.views import APIView
from rest_framework import status, filters
from django.http import JsonResponse
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django_filters.rest_framework import DjangoFilterBackend

from api_app.models import Room
from api_app.serializers import RoomSerializer

class RoomListCreate(APIView):
    # These attributes are used by the filter backends
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['room_type', 'price_per_night']
    search_fields = ['room_number', 'room_type']
    ordering_fields = ['room_number', 'room_type', 'price_per_night']

    def get(self, request, format=None):
        # Start with the base queryset
        room_list = Room.objects.all()

        # Manually apply filtering, searching, and ordering
        for backend in self.filter_backends:
            room_list = backend().filter_queryset(self.request, room_list, self)

        # Apply pagination using Django's Paginator
        page = request.GET.get('page', 1)
        limit = 10
        paginator = Paginator(room_list, limit)

        try:
            rooms = paginator.page(page)
        except PageNotAnInteger:
            rooms = paginator.page(1)
        except EmptyPage:
            rooms = paginator.page(paginator.num_pages)

        # Serialize the paginated data
        serializer = RoomSerializer(rooms, many=True)

        # Return the custom JSON response
        return JsonResponse({
            'success': True,
            'message': 'Rooms retrieved successfully',
            'data': serializer.data,
            'pagination': {
                'total_items': paginator.count,
                'total_pages': paginator.num_pages,
                'current_page': rooms.number,
                'limit': limit,
                'has_next': rooms.has_next(),
                'has_previous': rooms.has_previous(),
            }
        }, safe=False)

    def post(self, request, format=None):
        serializer = RoomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse({'success': True, 'message': 'Room created successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)
        return JsonResponse({'success': False, 'message': 'Invalid data', 'data': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class RoomRetrieveUpdateDestroy(APIView):
    def get(self, request, pk, format=None):
        try:
            room = Room.objects.get(pk=pk)
            serializer = RoomSerializer(room)
            return JsonResponse({'success': True, 'message': 'Room retrieved successfully', 'data': serializer.data})
        except Room.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Room not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk, format=None):
        try:
            room = Room.objects.get(pk=pk)
            serializer = RoomSerializer(room, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return JsonResponse({'success': True, 'message': 'Room updated successfully', 'data': serializer.data})
            return JsonResponse({'success': False, 'message': 'Invalid data', 'data': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        except Room.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Room not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk, format=None):
        try:
            room = Room.objects.get(pk=pk)
            room.delete()
            return JsonResponse({'success': True, 'message': 'Room deleted successfully'})
        except Room.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Room not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)
