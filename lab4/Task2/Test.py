from lab4.Task2.Customer import Customer
from lab4.Task2.Manager import Manager
from lab4.Task2.Order import Order
from lab4.Task2.OrderItem import OrderItem
from lab4.Task2.Product import Product
# product
p1 = Product(1, "Laptop Dell XPS 13", "Laptop", 25000000)
p2 = Product(2, "iPhone 15", "Smartphone", 32000000)
p3 = Product(3, "Tai nghe Sony WH-1000XM5", "Phụ kiện", 8500000)
p4 = Product(4, "Chuột Logitech MX Master 3S", "Phụ kiện", 2500000)
p5 = Product(5, "Màn hình LG UltraWide 34\"", "Màn hình", 15000000)
# customer
c1 = Customer(1, "Nguyễn Văn A", "Gold")
c2 = Customer(2, "Trần Thị B", "Silver")
c3 = Customer(3, "Lê Văn C", "Bronze")
# orderItem
oi1 = OrderItem(1, p1)
oi2 = OrderItem(2, p2)
oi3 = OrderItem(3, p3)
oi4 = OrderItem(5, p4)
# order
o1 = Order(101, "Pending", "2025-10-20", "2025-10-25", c1, [oi1, oi3])
o2 = Order(102, "Shipped", "2025-10-18", "2025-10-22", c2, [oi2])
o3 = Order(103, "Delivered", "2025-10-10", "2025-10-15", c3, [oi4, oi2, oi3])
#manager
manager = Manager([o1, o2, o3])
# 1
print(manager.getProductByCategoryAPrice("Phụ kiện", 2000000))
print("=============================================")
# 2


