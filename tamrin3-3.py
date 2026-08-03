class ProductPrice:
    def __init__(self, prices):
        self.prices = list(prices)

    def __len__(self):
        return len(self.prices)

    def _elem_op(self, other, op):
        # other can be scalar or ProductPrice
        if isinstance(other, ProductPrice):
            if len(self) != len(other):
                raise ValueError("طول لیست‌ها باید برابر باشد")
            return ProductPrice([op(a, b) for a, b in zip(self.prices, other.prices)])
        else:
            return ProductPrice([op(a, other) for a in self.prices])

    def __add__(self, other):
        return self._elem_op(other, lambda a, b: a + b)

    def __sub__(self, other):
        return self._elem_op(other, lambda a, b: a - b)

    def __mul__(self, other):
        return self._elem_op(other, lambda a, b: a * b)

    def __truediv__(self, other):
        def safe_div(a, b):
            if b == 0:
                raise ZeroDivisionError("تقسیم بر صفر مجاز نیست")
            return a / b
        return self._elem_op(other, safe_div)

    def __radd__(self, other):
        return self.__add__(other)

    def __rsub__(self, other):
        if isinstance(other, ProductPrice):
            return other.__sub__(self)
        return ProductPrice([other - a for a in self.prices])

    def __rmul__(self, other):
        return self.__mul__(other)

    def __rtruediv__(self, other):
        if isinstance(other, ProductPrice):
            return other.__truediv__(self)
        if any(a == 0 for a in self.prices):
            raise ZeroDivisionError("تقسیم بر صفر مجاز نیست")
        return ProductPrice([other / a for a in self.prices])

    def __lt__(self, other):
        if not isinstance(other, ProductPrice):
            raise TypeError("__lt__ فقط برای مقایسه دو ProductPrice است")
        if len(self) != len(other):
            raise ValueError("طول لیست‌ها باید برابر باشد")
        return [a < b for a, b in zip(self.prices, other.prices)]

    def mean(self):
        return sum(self.prices) / len(self.prices)

    def __repr__(self):
        return f"ProductPrice({self.prices})"


# لیست قیمت‌های دو فروشگاه
product_price_list1 = [5000, 10000, 15000, 6000, 25000, 12000, 14000, 10000, 7000, 20000]
product_price_list2 = [4000, 12000, 16000, 5000, 22000, 10000, 16000, 11000, 5000, 18000]

# نمونه‌سازی از کلاس
store1 = ProductPrice(product_price_list1)
store2 = ProductPrice(product_price_list2)

# میانگین قیمت هر کالا بین دو فروشگاه (حالت عادی)
mean_per_item = (store1 + store2) / 2

# حالت با 20% تخفیف
discount = 0.8
mean_per_item_discount = ((store1 * discount) + (store2 * discount)) / 2

# میانگین کلی هر فروشگاه (روی 10 کالا)
mean_store1 = store1.mean()
mean_store2 = store2.mean()
mean_store1_discount = (store1 * discount).mean()
mean_store2_discount = (store2 * discount).mean()

# مقایسه عنصر به عنصر: کدام فروشگاه ارزان‌تر است (در فروش عادی)
comparison = store1 < store2  # لیست بول: True یعنی store1 ارزان‌تر
store1_cheaper_count = sum(comparison)
store2_cheaper_count = len(comparison) - store1_cheaper_count

# نمایش نتایج
print("میانگین قیمت هر کالا بین دو فروشگاه (عادی):", mean_per_item.prices)
print("میانگین قیمت هر کالا بین دو فروشگاه (با 20% تخفیف):", mean_per_item_discount.prices)
print("میانگین کلی فروشگاه 1 (عادی):", mean_store1)
print("میانگین کلی فروشگاه 2 (عادی):", mean_store2)
print("میانگین کلی فروشگاه 1 (تخفیف):", mean_store1_discount)
print("میانگین کلی فروشگاه 2 (تخفیف):", mean_store2_discount)
print("در مقایسه عنصر به عنصر (عادی) لیست True یعنی فروشگاه1 ارزان‌تر:", comparison)
print("تعداد کالاهایی که فروشگاه1 ارزان‌تر است:", store1_cheaper_count)
print("تعداد کالاهایی که فروشگاه2 ارزان‌تر است:", store2_cheaper_count)
