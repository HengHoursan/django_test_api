from rest_framework import viewsets, filters
from api_app.models import Room
from api_app.serializers import RoomSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.response import Response
from rest_framework import status
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['room_type', 'price_per_night']
    search_fields = ['room_number', 'room_type']
    ordering_fields = ['room_number', 'room_type', 'price_per_night']

    def get_queryset(self):
        queryset = super().get_queryset()
        if 'ordering' not in self.request.GET:
            queryset = queryset.order_by('id')
        return queryset

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        page = request.GET.get('page', 1)
        limit = int(request.GET.get('limit', 10))
        paginator = Paginator(queryset, limit)

        try:
            rooms = paginator.page(page)
        except PageNotAnInteger:
            rooms = paginator.page(1)
        except EmptyPage:
            rooms = paginator.page(paginator.num_pages)

        serializer = self.get_serializer(rooms, many=True)

        return Response({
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
        })

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response({'success': True, 'message': 'Room created successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({'success': True, 'message': 'Room retrieved successfully', 'data': serializer.data})

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response({'success': True, 'message': 'Room updated successfully', 'data': serializer.data})

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({'success': True, 'message': 'Room deleted successfully'}, status=status.HTTP_204_NO_CONTENT)