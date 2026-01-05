from rest_framework import viewsets, filters
from api_app.models import CheckIn
from api_app.serializers import CheckInSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.response import Response
from rest_framework import status
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

class CheckInViewSet(viewsets.ModelViewSet):
    queryset = CheckIn.objects.all()
    serializer_class = CheckInSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['check_in_date', 'guest__id', 'room__id']
    search_fields = ['guest__full_name', 'room__room_number']
    ordering_fields = ['check_in_date', 'guest__full_name', 'room__room_number']

    def get_queryset(self):
        queryset = super().get_queryset()
        # Apply default ordering if not specified in request
        if 'ordering' not in self.request.GET:
            queryset = queryset.order_by('id')
        return queryset

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        page = request.GET.get('page', 1)
        limit = int(request.GET.get('limit', 10))
        paginator = Paginator(queryset, limit)

        try:
            checkins = paginator.page(page)
        except PageNotAnInteger:
            checkins = paginator.page(1)
        except EmptyPage:
            checkins = paginator.page(paginator.num_pages)

        serializer = self.get_serializer(checkins, many=True)

        return Response({
            'success': True,
            'message': 'Check-ins retrieved successfully',
            'data': serializer.data,
            'pagination': {
                'total_items': paginator.count,
                'total_pages': paginator.num_pages,
                'current_page': checkins.number,
                'limit': limit,
                'has_next': checkins.has_next(),
                'has_previous': checkins.has_previous(),
            }
        })

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response({'success': True, 'message': 'Check-in created successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({'success': True, 'message': 'Check-in retrieved successfully', 'data': serializer.data})

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response({'success': True, 'message': 'Check-in updated successfully', 'data': serializer.data})

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({'success': True, 'message': 'Check-in deleted successfully'}, status=status.HTTP_204_NO_CONTENT)