from rest_framework.views import APIView
from rest_framework import status, filters
from django.http import JsonResponse
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django_filters.rest_framework import DjangoFilterBackend

from api_app.models import Guest
from api_app.serializers import GuestSerializer

class GuestListCreate(APIView):
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['country']
    search_fields = ['full_name', 'contact']
    ordering_fields = ['full_name', 'country']

    def apply_filters(self, request, queryset):
        for backend in self.filter_backends:
            queryset = backend().filter_queryset(request, queryset, self)
        return queryset

    def get(self, request):
        guest_list = self.apply_filters(request, Guest.objects.all())

        # Default ordering (important)
        if 'ordering' not in request.GET:
            guest_list = guest_list.order_by('id')

        page = request.GET.get('page', 1)
        limit = int(request.GET.get('limit', 10))
        paginator = Paginator(guest_list, limit)

        try:
            guests = paginator.page(page)
        except PageNotAnInteger:
            guests = paginator.page(1)
        except EmptyPage:
            guests = paginator.page(paginator.num_pages)

        serializer = GuestSerializer(guests, many=True)

        return JsonResponse({
            'success': True,
            'message': 'Guests retrieved successfully',
            'data': serializer.data,
            'pagination': {
                'total_items': paginator.count,
                'total_pages': paginator.num_pages,
                'current_page': guests.number,
                'limit': limit,
                'has_next': guests.has_next(),
                'has_previous': guests.has_previous(),
            }
        })

    def post(self, request, format=None):
        serializer = GuestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse({'success': True, 'message': 'Guest created successfully', 'data': serializer.data}, status=status.HTTP_201_CREATED)
        return JsonResponse({'success': False, 'message': 'Invalid data', 'data': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


class GuestRetrieveUpdateDestroy(APIView):
    def get(self, request, pk, format=None):
        try:
            guest = Guest.objects.get(pk=pk)
            serializer = GuestSerializer(guest)
            return JsonResponse({'success': True, 'message': 'Guest retrieved successfully', 'data': serializer.data})
        except Guest.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Guest not found'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk, format=None):
        try:
            guest = Guest.objects.get(pk=pk)
            serializer = GuestSerializer(guest, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return JsonResponse({'success': True, 'message': 'Guest updated successfully', 'data': serializer.data})
            return JsonResponse({'success': False, 'message': 'Invalid data', 'data': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        except Guest.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Guest not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk, format=None):
        try:
            guest = Guest.objects.get(pk=pk)
            guest.delete()
            return JsonResponse({'success': True, 'message': 'Guest deleted successfully'})
        except Guest.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Guest not found'}, status=status.HTTP_404_NOT_FOUND)