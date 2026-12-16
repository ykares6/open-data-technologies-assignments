import math   # 导入math，用math.pi表示圆周率

#父类 Базовый класс
class Figure:
    """图形基类 Базовый класс фигуры"""
    def __init__(self, x, y):
        # 构造函数：所有图形都有中心坐标 x,y
        self.x = x      # 字段1：中心横坐标 центр X
        self.y = y       # 字段2：中心纵坐标 центр Y

    #字段读取方法 Методы чтения полей
    def get_x(self): return self.x    # 读中心 x
    def get_y(self): return self.y    # 读中心 y

    #字段修改方法 Методы изменения полей 
    def set_x(self, new_x): self.x = new_x    # 改中心 x
    def set_y(self, new_y): self.y = new_y    # 改中心 y

    # 移动 Перемещение
    def move(self, dx, dy):
        # 把中心从(x,y)移动到(x+dx, y+dy)
        self.x = self.x + dx    # x 加位移量
        self.y = self.y + dy    # y 加位移量
        print("已移动到 перемещено", "(", self.x, ",", self.y, ")")

    # 面积 父类留空，子类各自实现
    def area(self):
        # 父类不知道具体什么图形，没法算面积，留个空方法
        return 0

    # 打印基本信息 Вывод информации
    def show(self):
        print("中心 центр (", self.x, ",", self.y, ")")


# 子类1：圆 Класс Круг 
class Circle(Figure):
    """圆类 Класс круга"""

    def __init__(self, x, y, r):
        super().__init__(x, y)    # 让父类去初始化 x,y
        self.r = r       # 字段3：半径 радиус

    # 半径读写 Методы для радиуса
    def get_r(self): return self.r       # 读半径
    def set_r(self, new_r): self.r = new_r    # 改半径

    # 算面积 Вычисление площади
    def area(self):
        # 圆面积 = π × r²
        return math.pi * self.r * self.r

    # 打印信息（重写父类的 show）
    def show(self):
        # 先打中心（调父类 show），再打半径
        print("圆 круг: 中心 центр (", self.x, ",", self.y, ") 半径 радиус", self.r)


# 子类2：正方形 Класс Квадрат
class Square(Figure):
    """正方形类 Класс квадрата"""

    def __init__(self, x, y, side):
        super().__init__(x, y)    # 父类管 x,y
        self.side = side      # 字段3：边长 сторона

    # 边长读写
    def get_side(self): return self.side                # 读边长
    def set_side(self, new_side): self.side = new_side  # 改边长

    # 算面积
    def area(self):
        # 正方形面积=边长2
        return self.side * self.side

    # 打印信息
    def show(self):
        print("正方形 квадрат: 中心 центр (", self.x, ",", self.y, ") 边长 сторона", self.side)


# 子类3：长方形 Класс Прямоугольник
class Rectangle(Figure):
    """长方形类 Класс прямоугольника"""

    def __init__(self, x, y, w, h):
        super().__init__(x, y)    # 父类管 x,y
        self.w = w          # 字段3：宽 ширина
        self.h = h        # 字段4：高 высота

    # 宽高读写
    def get_w(self): return self.w          # 读宽
    def get_h(self): return self.h            # 读高
    def set_size(self, new_w, new_h):       # 同时改宽高
        self.w = new_w
        self.h = new_h

    # 算面积
    def area(self):
        # 长方形面积=宽×高
        return self.w * self.h

    # 打印信息
    def show(self):
        print("长方形 прямоугольник: 中心 центр (", self.x, ",", self.y, ") 宽 ширина", self.w, "高 высота", self.h)


# 演示 Демонстрация 

print("1. 创建图形 Создание фигур: ")
c = Circle(1, 2, 3)           # 圆心 (1,2)，半径 3
s = Square(0, 0, 4)          # 正方形中心 (0,0)，边长 4
r = Rectangle(2, 3, 5, 2)         # 长方形中心 (2,3)，宽 5 高 2

c.show()
s.show()
r.show()

print("2. 计算初始面积 Вычисление площади: ")
print("圆面积 площадь круга =", round(c.area(), 4))       # π×9 ≈ 28.2743
print("正方形面积 площадь квадрата =", s.area())        # 16
print("长方形面积 площадь прямоугольника =", r.area())       # 10

print("3. 移动 всех на (2,3) Перемещение: ")
c.move(2, 3)      # 圆心 (1,2) → (3,5)
s.move(2, 3)      # 中心 (0,0) → (2,3)
r.move(2, 3)      # 中心 (2,3) → (4,6)

c.show()
s.show()
r.show()

print("4. 改变尺寸后重算面积 Изменение размеров: ")
c.set_r(5)         # 半径 3 → 5
s.set_side(6)          # 边长 4 → 6
r.set_size(4, 5)        # 宽高 5×2 → 4×5
c.show()
s.show()
r.show()
print("新圆面积 новая площадь круга =", round(c.area(), 4))       # π×25 ≈ 78.5398
print("新正方形面积 новая площадь квадрата =", s.area())          # 36
print("新长方形面积 новая площадь прямоугольника =", r.area())    # 20