from django.db import models

class SanPham(models.Model):
    # Mã sản phẩm duy nhất
    ma_san_pham = models.CharField(max_length=50, unique=True)  

    # Tên sản phẩm
    ten_san_pham = models.CharField(max_length=255)  

    # Mô tả chi tiết sản phẩm
    mo_ta = models.TextField()  

    # Số trang sách
    so_trang = models.IntegerField(blank=True, null=True)  

    # Kích thước sách
    kich_thuoc = models.CharField(max_length=100, blank=True)  

    # Loại bìa
    loai_bia = models.CharField(max_length=50, blank=True)  

    # Link mua ngoài (Amazon, Shopee...)
    duong_dan_ngoai = models.URLField(blank=True, null=True)  

    # Giá mặc định
    gia_mac_dinh = models.DecimalField(max_digits=6, decimal_places=2)  

    # Ảnh đại diện
    anh_dai_dien = models.ImageField(upload_to="anh_san_pham/", blank=True, null=True)  

    # Trạng thái yêu thích: 0 = bình thường, 1 = yêu thích
    yeu_thich = models.IntegerField(default=0)  

    # Ngày tạo
    ngay_tao = models.DateTimeField(auto_now_add=True)  

    # Ngày cập nhật
    ngay_cap_nhat = models.DateTimeField(auto_now=True)  

    def __str__(self):
        return self.ten_san_pham



