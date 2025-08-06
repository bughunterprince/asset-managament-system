from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Asset
from .serializers import AssetSerializer

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def protected_view(request):
    return Response({"message": "Hello, you are authenticated!"})

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])  # Re-enabled authentication
def asset_list_create(request):
    if request.method == 'GET':
        print(f"Received GET request for assets from user: {request.user.username}")
        # Filter assets by the current logged-in user
        assets = Asset.objects.filter(added_by=request.user)
        serializer = AssetSerializer(assets, many=True)
        print(f"Returning {len(assets)} assets for user {request.user.username}")
        return Response(serializer.data)
    
    elif request.method == 'POST':
        print(f"Received POST request to create asset from user: {request.user.username}")
        print("Request data:", request.data)
        print("User:", request.user)
        print("Is authenticated:", request.user.is_authenticated)
        
        serializer = AssetSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            asset = serializer.save()
            print(f"Asset created successfully by {request.user.username}:", asset)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            print("Serializer errors:", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])  # Re-enabled authentication
def asset_detail(request, pk):
    try:
        # Only allow users to access their own assets
        asset = Asset.objects.get(pk=pk, added_by=request.user)
    except Asset.DoesNotExist:
        return Response({'error': 'Asset not found or you do not have permission to access it'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = AssetSerializer(asset)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = AssetSerializer(asset, data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        asset.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
@permission_classes([IsAuthenticated])  # Re-enabled authentication
def user_assets(request):
    """Get assets created by the current user"""
    assets = Asset.objects.filter(added_by=request.user)
    serializer = AssetSerializer(assets, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_all_assets(request):
    """Get all assets - only for admin users"""
    if not request.user.is_staff:
        return Response({'error': 'Admin access required'}, status=status.HTTP_403_FORBIDDEN)
    
    assets = Asset.objects.all()
    serializer = AssetSerializer(assets, many=True)
    return Response(serializer.data)
