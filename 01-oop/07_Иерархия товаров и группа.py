# 父类 商品
class Product:
    """商品基类 Базовый класс товара"""

    def __init__(self, name, price, quantity=1):
        # quantity=1 表示数量可以不传，默认 1 个
        self.name = name        # 字段1：商品名 название
        self.price = price      # 字段2：单价 цена
        self.quantity = quantity    # 字段3：数量 количество

    # 字段读取 Методы чтения
    def get_name(self): return self.name       # 读名称
    def get_price(self): return self.price      # 读单价
    def get_quantity(self): return self.quantity  # 读数量

    # 字段修改 Методы изменения
    def set_price(self, p): self.price = p     # 改单价
    def set_quantity(self, q): self.quantity = q      # 改数量

    # 小计 Стоимость позиции
    def subtotal(self):
        return self.price * self.quantity    # 小计=单价×数量

    # 打印 Вывод
    def show(self):
        print("商品 товар:", self.name,
              "单价 цена:", self.price,
              "数量 количество:", self.quantity,
              "小计 итого:", self.subtotal())


# 子类1 食品
class Food(Product):
    """食品类 Класс продуктов питания"""

    def __init__(self, name, price, quantity=1, expire_days=0):
        super().__init__(name, price, quantity)   # 父类管 name/price/quantity
        self.expire_days = expire_days            # 字段4：保质期天数 срок годности

    def get_expire_days(self): return self.expire_days       # 读保质期
    def set_expire_days(self, d): self.expire_days = d       # 改保质期

    def show(self):
        print("食品 продукт:", self.name,
              "单价 цена:", self.price,
              "数量 количество:", self.quantity,
              "保质期 срок годности:", self.expire_days, "天 дней",
              "小计 итого:", self.subtotal())


# 子类2 电子
class Electronics(Product):
    """电子类 Класс электроники"""

    def __init__(self, name, price, quantity=1, warranty_years=0):
        super().__init__(name, price, quantity)   # 父类管 name/price/quantity
        self.warranty_years = warranty_years      # 字段4：保修年数 гарантия

    def get_warranty_years(self): return self.warranty_years       # 读保修
    def set_warranty_years(self, y): self.warranty_years = y       # 改保修

    def show(self):
        print("电子 электроника:", self.name,
              "单价 цена:", self.price,
              "数量 количество:", self.quantity,
              "保修 гарантия:", self.warranty_years, "年 лет",
              "小计 итого:", self.subtotal())


# 子类3 服装
class Clothing(Product):
    """服装类 Класс одежды"""

    def __init__(self, name, price, quantity=1, size="M"):
        super().__init__(name, price, quantity)   # 父类管 name/price/quantity
        self.size = size             # 字段4：尺码 размер

    def get_size(self): return self.size          # 读尺码
    def set_size(self, s): self.size = s          # 改尺码

    def show(self):
        print("服装 одежда:", self.name,
              "单价 цена:", self.price,
              "数量 количество:", self.quantity,
              "尺码 размер:", self.size,
              "小计 итого:", self.subtotal())


# 商品组类 
class ProductGroup:
    """商品组类 Класс группы товаров"""

    def __init__(self, group_name=""):
        self.group_name = group_name   # 字段1：组名 название группы
        self.products = []        # 字段2：装商品的列表 список товаров

    def get_group_name(self): return self.group_name        # 读组名
    def set_group_name(self, n): self.group_name = n        # 改组名

    # 加入商品 Добавление товара
    def add(self, product):
        self.products.append(product)      # 把商品加到列表末尾
        print("已加入 добавлен:", product.get_name())

    # 移除商品 Удаление товара
    def remove(self, product):
        if product in self.products:       # in 判断这个商品在不在列表里
            self.products.remove(product)  # 从列表里删掉
            print("已移除 удалён:", product.get_name())

    # 计算整组总价 Стоимость всей группы
    def total(self):
        s = 0             # 累加器，从 0 开始
        for p in self.products:            # 逐个取出商品
            s = s + p.subtotal()           # 累加每个商品的小计
        return s        # 返回总价

    # 打印整组 Вывод группы
    def show(self):
        print("商品组 группа товаров:", self.group_name,)
        for p in self.products:       # 逐个打印商品信息
            p.show()
        print("组总价 итого по группе:", self.total())


# 演示 Демонстрация 

print("1. 创建第一组 食品 Группа 1 продукты： ")
g1 = ProductGroup("食品 продукты")
# 面包 50×2 = 100
g1.add(Food("Хлеб 面包", 50, 2, 3))
# 牛奶 80×3 = 240
g1.add(Food("Молоко 牛奶", 80, 3, 7))
g1.show()       # 预期 340

print("2. 创建第二组 电子和服装 Группа 2 электроника и одежда： ")
g2 = ProductGroup("电子和服装 электроника и одежда")
# 耳机 3000×1 = 3000
g2.add(Electronics("Наушники 耳机", 3000, 1, 2))
# T恤 1500×2 = 3000
g2.add(Clothing("Футболка T恤", 1500, 2, "L"))
g2.show()       # 预期 6000

print("3. 两组总计 Общий итог： ")
print("全部总价 общая стоимость:", g1.total() + g2.total())   # 340 + 6000 = 6340

print("4. setter 演示 Демонстрация setter： ")
# 把面包的单价改成 60，数量改成 3，重算组总价
bread = g1.products[0]        # 取组里第一个商品（下标 0 是第一个）
bread.set_price(60)         # 单价 50 → 60
bread.set_quantity(3)         # 数量 2 → 3
print("修改面包后 после изменения хлеба:")
g1.show()         # 预期：面包 60×3=180，组总价 180+240=420

print("5. remove 演示 Демонстрация удаления： ")
g1.remove(bread)         # 把面包从组里删掉
g1.show()             # 预期：只剩牛奶 240