import math   # 导入math模块 后面用math.sqrt()开平方

class QuadraticEquation:
    """二次方程类 Класс квадратного уравнения"""
    def __init__(self, a, b, c):    # 构造函数，创建对象时传入三个系数
        self.a = a          # 字段1二次项系数 a
        self.b = b        # 字段2一次项系数 b
        self.c = c       # 字段3常数项 c

    #字段读取方法 Методы чтения полей
    def get_a(self):       # 读a
        return self.a
    def get_b(self):      # 读b
        return self.b
    def get_c(self):       # 读c
        return self.c

    #字段修改方法 Методы изменения полей
    def set_a(self, new_a):     # 改a
        self.a = new_a
    def set_b(self, new_b):     # 改b
        self.b = new_b
    def set_c(self, new_c):    # 改c
        self.c = new_c

    #解方程 Метод решения
    def solve(self):
        if self.a == 0:   #a=0 就不是二次方程了直接提示并返回
            print("a = 0，不是二次方程 a = 0, не квадратное уравнение")
            return None, None      # 没有根返回两个None

        # 算判别式D=b2-4ac
        d = self.b * self.b - 4 * self.a * self.c
        print("判别式 Дискриминант: D =", d)

        if d > 0:
            #两个不同的实根x=(-b±√D)/2a
            x1 = (-self.b + math.sqrt(d)) / (2 * self.a)
            x2 = (-self.b - math.sqrt(d)) / (2 * self.a)
            x1 = round(x1, 4)       #保留4位小数方便看
            x2 = round(x2, 4)
            print("两个实根 Два корня: x1 =", x1, " x2 =", x2)
            return x1, x2
        elif d == 0:
            # 一个重根 x=-b/2a
            x = -self.b / (2 * self.a)
            x = round(x, 4)
            print("一个重根 Один корень: x =", x)
            return x, x
        else:
            #D<0，实数范围内无解
            print("无实根 Нет действительных корней")
            return None, None

    #打印方程 Метод вывода
    def show(self):
        print("方程 Уравнение:", self.a, "x^2 +", self.b, "x +", self.c, "= 0")


#演示 Демонстрация

# 例1：x2-5x+6=0，D=25-24=1>0，两个根2和3
print("例1 Пример 1: ")
eq1 = QuadraticEquation(1, -5, 6)
eq1.show()
eq1.solve()

# 例2：x2-4x+4=0，D=16-16=0，一个重根 2
print("例2 Пример 2: ")
eq2 = QuadraticEquation(1, -4, 4)
eq2.show()
eq2.solve()

# 例3：x2+x+1=0，D=1-4=-3<0，无实根
print("例3 Пример 3: ")
eq3 = QuadraticEquation(1, 1, 1)
eq3.show()
eq3.solve()

# 例4：a=0，不是二次方程
print("例4 Пример 4: ")
eq4 = QuadraticEquation(0, 2, 1)
eq4.show()
eq4.solve()

# 例5：演示setter改系数
# 把 eq3的c从1改成-2，变成x2+x-2=0，D=1+8=9，根1和-2
print("例5 setter 演示 Пример 5: ")
eq3.set_c(-2)       # 用 setter 修改常数项
eq3.show()           # 看方程变了没
eq3.solve()          # 重新解