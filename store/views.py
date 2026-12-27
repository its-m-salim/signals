from django.shortcuts import render
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from .serializers import *
from .models import*
from rest_framework.decorators import action
from rest_framework.response import Response


class CategoryView(ModelViewSet):
    queryset = Category.objects.filter(is_deleted=False)
    serializer_class = CategorySerializer


    @action(detail=True, methods=['post', 'get'])
    def hard_delete(self, request, pk=None):
        queryset = self.queryset
        category = queryset.filter(id =pk).first()

        if category:
            category.hard_delete()
            return Response({"message": "category hard deleted"})
        return Response({'error': "category not found"})

    @action(detail=True, methods=['get', 'post'])
    def restore(self, request, pk):
        queryset = Category.objects.filter(id = pk, is_deleted = True).first()

        if queryset:
            queryset.is_deleted = False
            queryset.deleted_at = None
            queryset.save()
            return Response({'message': "category restored "})

        return Response({'error': "category not found"})






