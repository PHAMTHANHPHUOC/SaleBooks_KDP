from django.shortcuts import render,redirect
from django.http import HttpResponse, JsonResponse
from ..serializers import UserSerializer
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from rest_framework.response import Response
from rest_framework.decorators import api_view
import json
from django.shortcuts import get_object_or_404
from rest_framework.decorators import authentication_classes,permission_classes
from rest_framework.authentication import SessionAuthentication,TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from core.models.SanPham import SanPham
from django.core.mail import send_mail
from django.contrib.auth.hashers import make_password
from django.contrib.auth import authenticate
from django.conf import settings
import uuid
from core.serializers import SanPhamSerializer
from django.contrib.auth import get_user_model
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
import logging
logger = logging.getLogger(__name__)

@api_view(['GET'])
def san_pham_data(request):
    """
    Trả về dữ liệu sản phẩm cho trang chủ
    """
    try:
        # Giả sử bạn có một mô hình Sản Phẩm
        san_phams = SanPham.objects.all()  # Thay thế bằng mô hình thực tế của bạn
        serializer = SanPhamSerializer(san_phams, many=True)
        return Response({
            'status': True,
            'data': serializer.data
        })
    except Exception as e:
        logger.error(f"Lỗi khi lấy dữ liệu sản phẩm: {str(e)}")
        return Response({
            'status': False,
            'message': "Lỗi khi lấy dữ liệu sản phẩm"
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)