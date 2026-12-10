from warehouse_ims.products import StockItem,BaseProduct

print("===== SECURE WAREHOUSE IMS =====")

p = StockItem("SKU-99", "Router", 4500.0, 10, "A", "4")

print("Product:", p.name)
print("SKU:", p.sku)
print("Quantity:", p.quantity)
print("Location:", p.location.get_code())
print("Tax: Rs.", p.calculate_tax())

# Negative quantity test
p2 = StockItem("SKU-100", "Mouse", 500, -5, "B", "2")
print("Negative Quantity Test:", p2.quantity)

# Restock test
p.restock(5)
print("Updated Quantity:", p.quantity)

# Invalid restock test
try:
    p.restock(-2)
except ValueError as e:
    print("Error:", e)

# Abstract class test
try:
    BaseProduct("SKU-1", "Test", 100)
except TypeError as e:
    print("Abstract Class Test: Passed")