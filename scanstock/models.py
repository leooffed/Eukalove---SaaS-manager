from django.db import models
import qrcode
from io import BytesIO
from django.core.files import File
from core.models import Organization, User
import uuid

class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="products")
    name = models.CharField(max_length=255)
    sku = models.CharField(max_length=100, unique=True)
    min_stock = models.IntegerField(default=0)
    current_stock = models.IntegerField(default=0)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True)
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} (SKU: {self.sku})"
    
    def generate_qr(self):
        # L'URL scannée pointera vers /scan/{product_id} (frontend Next.js)
        qr_data = f"https://ton-domaine.com/scan/{self.id}"
        qr = qrcode.QRCode(version=1, box_size=10, border=2)
        qr.add_data(qr_data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        filename = f"qr-{self.id}.png"
        self.qr_code.save(filename, File(buffer), save=False)

    def save(self, *args, **kwargs):  
        if not self.sku:
            self.sku = f"SKU-{uuid.uuid4().hex[:6].upper()}"
        if not self.qr_code:
            self.generate_qr_code()
        super().save(*args, **kwargs)
    
class StockMovement(models.Model):
    MOVEMENT_TYPES = (
        ('IN', 'Entrée'),
        ('OUT', 'Sortie'),
    )

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="stock_movements")
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="stock_movements"
    )
    # gerer via type
    quantity = models.IntegerField()
    movement_type = models.CharField(max_length=3, choices=MOVEMENT_TYPES, default='IN')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return super().__str__() + f" - {self.product.name} - {self.movement_type} - {self.quantity}"