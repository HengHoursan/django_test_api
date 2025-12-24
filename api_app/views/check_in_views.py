from rest_framework.views import APIView
from rest_framework import status, filters
from django.http import JsonResponse
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django_filters.rest_framework import DjangoFilterBackend

from api_app.models import CheckIn
from api_app.serializers import CheckInSerializer

class CheckInListCreate(APIView):
    # These attributes are used by the filter backends
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['check_in_date', 'guest__id', 'room__id']
    search_fields = ['guest__full_name', 'room__room_number']
    ordering_fields = ['check_in_date', 'guest__full_name', 'room__room_number']

    def get(self, request, format=None):
        # Start with the base queryset
        checkin_list = CheckIn.objects.all()

        # Manually apply filtering, searching, and ordering
        for backend in self.filter_backends:
            checkin_list = backend().filter_queryset(self.request, checkin_list, self)

        # Apply pagination using Django's Paginator
        page = request.GET.get('page', 1)
        limit = 10
        paginator = Paginator(checkin_list, limit)

        try:
            checkins = paginator.page(page)
        except PageNotAnInteger:
            checkins = paginator.page(1)
        except EmptyPage:
            checkins = paginator.page(paginator.num_pages)

        # Serialize the paginated data
        serializer = CheckInSerializer(checkins, many=True)

        # Return the custom JSON response
        return JsonResponse({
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
        }, safe=False)

    def post(self, request, format=None):
        serializer = CheckInSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse({'success': True, 'message': 'Check-in created successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)
        return JsonResponse({'success': False, 'message': 'Invalid data', 'data': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class CheckInRetrieveUpdateDestroy(APIView):
    def get(self, request, pk, format=None):
        try:
            checkin = CheckIn.objects.get(pk=pk)
            serializer = CheckInSerializer(checkin)
            return JsonResponse({'success': True, 'message': 'Check-in retrieved successfully', 'data': serializer.data})
        except CheckIn.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'CheckIn not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk, format=None):
        try:
            checkin = CheckIn.objects.get(pk=pk)
            serializer = CheckInSerializer(checkin, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return JsonResponse({'success': True, 'message': 'Check-in updated successfully', 'data': serializer.data})
            return JsonResponse({'success': False, 'message': 'Invalid data', 'data': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        except CheckIn.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'CheckIn not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk, format=None):
        try:
            checkin = CheckIn.objects.get(pk=pk)
            checkin.delete()
            return JsonResponse({'success': True, 'message': 'CheckIn deleted successfully'})
        except CheckIn.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'CheckIn not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)