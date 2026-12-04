from datetime import timedelta
from decimal import Decimal, ROUND_HALF_UP

from django.db import models
from django.db.models import Sum
from django.utils import timezone


class Category(models.Model):
    id = models.AutoField(primary_key=True, db_column='category_id')
    category_name = models.TextField()

    class Meta:
        managed = False
        db_table = 'categories'

    def __str__(self):
        return self.category_name


class Subcategory(models.Model):
    id = models.AutoField(primary_key=True, db_column='subcategory_id')
    category = models.ForeignKey(
        Category, on_delete=models.DO_NOTHING,
        db_column='category_id', related_name='subcategories'
    )
    subcategory_name = models.TextField()

    class Meta:
        managed = False
        db_table = 'subcategories'

    def __str__(self):
        return self.subcategory_name


class Manufacturer(models.Model):
    id = models.AutoField(primary_key=True, db_column='manufacturer_id')
    manufacturer_name = models.TextField()

    class Meta:
        managed = False
        db_table = 'manufacturers'

    def __str__(self):
        return self.manufacturer_name


class Variant(models.Model):
    id = models.AutoField(primary_key=True, db_column='variant_id')
    execution = models.TextField()

    class Meta:
        managed = False
        db_table = 'variants'

    def __str__(self):
        return self.execution


class Product(models.Model):
    id = models.AutoField(primary_key=True, db_column='product_id')
    article = models.TextField()
    category = models.ForeignKey(
        Category, on_delete=models.DO_NOTHING,
        db_column='category_id', related_name='products'
    )
    subcategory = models.ForeignKey(
        Subcategory, on_delete=models.DO_NOTHING,
        db_column='subcategory_id', related_name='products'
    )
    image = models.TextField(blank=True, null=True)
    product_name = models.TextField()
    manufacturer = models.ForeignKey(
        Manufacturer, on_delete=models.DO_NOTHING,
        db_column='manufacturer_id', related_name='products'
    )
    description = models.TextField(blank=True, null=True)
    material = models.TextField(blank=True, null=True)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'products'

    def __str__(self):
        return self.product_name

    @property
    def total_quantity(self):
        result = self.stock_items.aggregate(
            total=Sum('available_quantity')
        )
        return result['total'] or 0

    @property
    def quantity_as_word(self):
        if self.total_quantity > 5:
            return 'Много'
        return 'Мало'

    @property
    def low_stock(self):
        return self.total_quantity <= 3

    @property
    def has_previous_month_orders(self):
        today = timezone.localdate()
        first_day_this_month = today.replace(day=1)
        last_day_previous_month = first_day_this_month - timedelta(days=1)
        first_day_previous_month = last_day_previous_month.replace(day=1)

        return OrderItem.objects.filter(
            stock_item__product=self,
            order__order_date__gte=first_day_previous_month.isoformat(),
            order__order_date__lt=first_day_this_month.isoformat()
        ).exists()

    @property
    def has_discount(self):
        return not self.has_previous_month_orders

    @property
    def discounted_price(self):
        price = Decimal(self.base_price) * Decimal('0.75')
        return price.quantize(Decimal('1'), rounding=ROUND_HALF_UP)

    @property
    def final_price(self):
        if self.has_discount:
            return self.discounted_price
        return self.base_price


class StockItem(models.Model):
    id = models.AutoField(primary_key=True, db_column='stock_item_id')
    product = models.ForeignKey(
        Product, on_delete=models.DO_NOTHING,
        db_column='product_id', related_name='stock_items'
    )
    variant = models.ForeignKey(
        Variant, on_delete=models.DO_NOTHING,
        db_column='variant_id', related_name='stock_items'
    )
    available_quantity = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'stock_items'


class Order(models.Model):
    id = models.AutoField(primary_key=True, db_column='order_id')
    order_number = models.IntegerField()
    order_date = models.TextField()
    user_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'orders'


class OrderItem(models.Model):
    id = models.AutoField(primary_key=True, db_column='order_item_id')
    order = models.ForeignKey(
        Order, on_delete=models.DO_NOTHING,
        db_column='order_id', related_name='items'
    )
    stock_item = models.ForeignKey(
        StockItem, on_delete=models.DO_NOTHING,
        db_column='stock_item_id', related_name='order_items'
    )
    quantity = models.IntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'order_items'
