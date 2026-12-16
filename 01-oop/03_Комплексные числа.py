class ComplexNumber:
    """复数类 Класс комплексного числа"""
    def __init__(self, real, imag):  # 构造函数，传入实部和虚部
        self.real = real      # 字段1：实部 действительная часть
        self.imag = imag      # 字段2：虚部 мнимая часть

    #字段读取方法 Методы чтения полей
    def get_real(self):    # 读实部
        return self.real
    def get_imag(self):     # 读虚部
        return self.imag

    # 字段修改方法 Методы изменения полей
    def set_real(self, new_real):      # 改实部
        self.real = new_real
    def set_imag(self, new_imag):      # 改虚部
        self.imag = new_imag

    #加法 Сложение 
    def __add__(self, other):
        # z1+z2：实部加实部，虚部加虚部
        new_real = self.real + other.real      # 新实部
        new_imag = self.imag + other.imag      # 新虚部
        return ComplexNumber(new_real, new_imag)   # 返回一个新对象

    #减法 Вычитание
    def __sub__(self, other):
        # z1-z2：实部减实部，虚部减虚部
        new_real = self.real - other.real      # 新实部
        new_imag = self.imag - other.imag      # 新虚部
        return ComplexNumber(new_real, new_imag)   # 返回一个新对象

    # 乘法 Умножение
    def __mul__(self, other):
        # z1*z2:(ac-bd)+(ad+bc)i
        new_real = self.real * other.real - self.imag * other.imag   # 实部 ac-bd
        new_imag = self.real * other.imag + self.imag * other.real   #虚部 ad+bc
        return ComplexNumber(new_real, new_imag)   # 返回一个新对象

    # 打印复数 Вывод числа
    def show(self):
        # 虚部>=0时显示"a + bi"，虚部<0时显示"a - |b|i"
        if self.imag >= 0:
            print(self.real, "+", self.imag, "i")
        else:
            print(self.real, "-", -self.imag, "i")   #负号单独打，绝对值给数字


#演示 Демонстрация
# 造两个复数：z1=3+4i，z2=1-2i
z1 = ComplexNumber(3, 4)
z2 = ComplexNumber(1, -2)

print("z1 = ", end="")     # end="" 表示打印后不换行，接着打
z1.show()                  # 输出：3+4i
print("z2 = ", end="")
z2.show()        # 输出：1-2i

print("---")
print("加法 Сложение:")       
z3 = z1 + z2          # 调 __add__，返回新对象
print("z1 + z2 = ", end="")
z3.show()          # 预期4+2i

print("减法 Вычитание:")
z4 = z1 - z2          # 调 __sub__
print("z1 - z2 = ", end="")
z4.show()      # 预期：2 + 6 i

print("乘法 Умножение:")
z5 = z1 * z2        # 调 __mul__
print("z1 * z2 = ", end="")
z5.show()       # 预期：11 - 2 i

print("---")
print("getter 演示 Демонстрация getter:")
print("z1 实部 действительная часть =", z1.get_real())   # 应该 3
print("z1 虚部 мнимая часть =", z1.get_imag())       # 应该 4

print("setter 演示 Демонстрация setter:")
z1.set_real(10)           # 把z1实部改成10
z1.set_imag(0)            # 把z1虚部改成0
print("修改后 z1 после изменения = ", end="")
z1.show()              # 预期：10 + 0 i