import math   # 导入math模块，用sqrt开方、acos反余弦、degrees弧度转角度

class Vector3D:
    """三维向量类 Класс трёхмерного вектора"""
    def __init__(self, x1, y1, z1, x2, y2, z2):
        # 构造函数：传入起点(x1,y1,z1)和终点(x2,y2,z2)共6个坐标
        self.x1 = x1     #起点横坐标 X1
        self.y1 = y1     # 起点纵坐标 Y1
        self.z1 = z1     # 起点竖坐标 Z1
        self.x2 = x2     #终点横坐标 X2
        self.y2 = y2     # 终点纵坐标 Y2
        self.z2 = z2     # 终点竖坐标 Z2
        self.vx = x2 - x1    # x 方向分量 终点减起点
        self.vy = y2 - y1    # y 方向分量
        self.vz = z2 - z1    # z 方向分量

    #字段读取方法 Методы чтения полей
    def get_x1(self): return self.x1    # 读起点 x
    def get_y1(self): return self.y1    # 读起点 y
    def get_z1(self): return self.z1    # 读起点 z
    def get_x2(self): return self.x2    # 读终点 x
    def get_y2(self): return self.y2    # 读终点 y
    def get_z2(self): return self.z2    # 读终点 z
    def get_vx(self): return self.vx    # 读分量 x
    def get_vy(self): return self.vy    # 读分量 y
    def get_vz(self): return self.vz    # 读分量 z

    #字段修改方法 Методы изменения полей
    def set_start(self, x, y, z):
        # 修改起点坐标，并重新计算三个分量
        self.x1 = x          # 新起点 x
        self.y1 = y          # 新起点 y
        self.z1 = z      # 新起点 z
        self.vx = self.x2 - self.x1    # 重算 vx
        self.vy = self.y2 - self.y1    # 重算 vy
        self.vz = self.z2 - self.z1    # 重算 vz

    def set_end(self, x, y, z):
        # 修改终点坐标，并重新计算三个分量
        self.x2 = x       # 新终点 x
        self.y2 = y      # 新终点 y
        self.z2 = z        # 新终点 z
        self.vx = self.x2 - self.x1    # 重算 vx
        self.vy = self.y2 - self.y1    # 重算 vy
        self.vz = self.z2 - self.z1    # 重算 vz

    #加法 Сложение
    def __add__(self, other):
        # u+v：分量相加，结果向量起点放原点(0,0,0)
        return Vector3D(0, 0, 0,
                        self.vx + other.vx,
                        self.vy + other.vy,
                        self.vz + other.vz)

    #减法 Вычитание
    def __sub__(self, other):
        # u-v：分量相减
        return Vector3D(0, 0, 0,
                        self.vx - other.vx,
                        self.vy - other.vy,
                        self.vz - other.vz)

    #点积 Скалярное произведение
    def dot(self, other):
        # u·v=ux*vx+uy*vy+uz*vz，结果是一个数字，不是向量
        return self.vx * other.vx + self.vy * other.vy + self.vz * other.vz

    #向量长度 Длина вектора
    def length(self):
        # |u| = √(vx² + vy² + vz²)，用乘法代替乘方新手看得更清
        square = self.vx * self.vx + self.vy * self.vy + self.vz * self.vz
        return math.sqrt(square)   # math.sqrt 就是开平方

    # 两向量夹角 Угол между векторами
    def angle(self, other):
        # 公式cosθ = (u·v) / (|u| × |v|)
        cos_theta = self.dot(other) / (self.length() * other.length())
        # 浮点误差可能让 cos 略大于1或小于-1，夹一下防止 acos 报错
        if cos_theta > 1:
            cos_theta = 1
        if cos_theta < -1:
            cos_theta = -1
        rad = math.acos(cos_theta)       # 反余弦得到弧度
        return math.degrees(rad)    # 弧度转角度

    # 打印向量 Вывод
    def show(self):
        print("起点 начало (", self.x1, ",", self.y1, ",", self.z1, ")",
              "-> 终点 конец (", self.x2, ",", self.y2, ",", self.z2, ")")
        print("  分量 компоненты: (", self.vx, ",", self.vy, ",", self.vz, ")")


# 演示 Демонстрация

# u：起点(0,0,0)，终点(1,2,3)，分量 (1,2,3)
u = Vector3D(0, 0, 0, 1, 2, 3)
# v：起点(1,1,1)，终点(4,6,8)，分量 (3,5,7)
v = Vector3D(1, 1, 1, 4, 6, 8)

print("u: ")
u.show()
print("v: ")
v.show()

print("加法 Сложение: ")
w1 = u + v
w1.show()     # 预期分量 (4,7,10)

print("减法 Вычитание: ")
w2 = u - v
w2.show()     # 预期分量 (-2,-3,-4)

print("点积 Скалярное произведение: ")
print("u·v =", u.dot(v))     # 预期 34

print("长度 Длина вектора: ")
print("|u| =", round(u.length(), 4))     # 预期 3.7417
print("|v| =", round(v.length(), 4))     # 预期 9.1104

print("夹角 Угол между векторами: ")
print("angle(u,v) =", round(u.angle(v), 4), "度 градусов")   # 预期约 4.12

print("setter 演示 Демонстрация setter: ")
u.set_end(2, 4, 6)       # 把 u 终点改成 (2,4,6)，起点没动，分量变 (2,4,6)
print("修改后 u после изменения:")
u.show()          # 预期分量 (2,4,6)