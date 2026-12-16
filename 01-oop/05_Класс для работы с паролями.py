import random   # 导入random 用来随机选字符、打乱顺序
import string   # 导入string 里面有现成的字母表字符串

class Password:
    """密码类 Класс для работы с паролями"""
    def __init__(self, password=""):   # 构造函数：可以传一个初始密码，不传就默认空字符串
        self.password = password      # 当前密码

    #字段读取方法 Методы чтения полей
    def get_password(self):    # 读密码
        return self.password

    #字段修改方法 Методы изменения полей
    def set_password(self, new_password):   # 改密码
        self.password = new_password

    #生成安全密码 Генерация безопасного пароля
    def generate(self, length=12):
        # length 默认 12，调用时不传就用 12
        if length < 10:         # 题目要求至少10个字符
            length = 10        # 传进来小于10，强制改成10
            print("长度不足10，已自动改为10 длина меньше 10, установлено 10")

        # 第一步：先保证三种字符各至少一个
        chars = []      # 空列表，装字符
        chars.append(random.choice(string.ascii_lowercase))   # 随机1个小写 a-z
        chars.append(random.choice(string.ascii_uppercase))   # 随机1个大写 A-Z
        chars.append(random.choice(string.digits))            # 随机1个数字 0-9

        # 第二步：剩下的长度从全部字符里随机抽
        all_chars = string.ascii_lowercase + string.ascii_uppercase + string.digits
        # all_chars 就是 a-z + A-Z + 0-9 拼成的一大串，用来随机取
        need = length - 3       # 还需要补几个字符
        for i in range(need):         # 循环 need 次
            chars.append(random.choice(all_chars))   # 每次随机取一个加进去

        # 第三步：打乱顺序，避免前三位固定是"小写+大写+数字"
        random.shuffle(chars)      # 原地打乱列表顺序

        # 第四步：列表拼成字符串，存进字段，返回
        self.password = "".join(chars)   # join 把列表拼成一个字符串
        return self.password

    # 检查密码是否安全 Проверка безопасности
    def check(self, pwd=None):
        # pwd 不传就检查字段里存的那个密码
        if pwd is None:
            pwd = self.password

        # 检查1：长度至少10
        if len(pwd) < 10:
            return False, "长度不足10 长度 меньше 10"   # 返回"不安全+原因"

        # 检查2/3/4：三种字符各至少要出现一次
        has_lower = False    # 开关：有没有小写
        has_upper = False    # 开关：有没有大写
        has_digit = False    # 开关：有没有数字
        for ch in pwd:     # 一个字符一个字符过
            if ch in string.ascii_lowercase: # 如果这个字符是小写字母
                has_lower = True             # 打开小写开关
            elif ch in string.ascii_uppercase:   # 如果是大写字母
                has_upper = True              # 打开大写开关
            elif ch in string.digits:            # 如果是数字
                has_digit = True             # 打开数字开关

        # 检查完循环，看三个开关是不是都开了
        if has_lower == False:
            return False, "缺少小写字母  Нет строчных букв"
        if has_upper == False:
            return False, "缺少大写字母 Нет заглавных букв"
        if has_digit == False:
            return False, "缺少数字 Нет цифр"

        # 全部通过
        return True, "安全 пароль безопасный"


# 演示 Демонстрация

p = Password()     # 创建一个空密码对象

print("1. 生成密码 Генерация пароля: ")
pwd1 = p.generate()      # 用默认长度12生成
print("生成的密码 сгенерированный пароль:", pwd1)
print("长度 длина:", len(pwd1))

print("2. 检查生成的密码 Проверка сгенерированного: ")
ok, reason = p.check(pwd1)      # check返回两个值，分别接住
print("结果 результат:", ok, reason)

print("3. 检查不合格的密码 Проверка небезопасных: ")
# 情况A：太短
print("密码 пароль 'Ab1':", p.check("Ab1"))
# 情况B：长度够，但全小写
print("密码 пароль 'abcdefghij':", p.check("abcdefghij"))
# 情况C：长度够，有小写有数字，但没大写
print("密码 пароль 'abcdef1234':", p.check("abcdef1234"))
# 情况D：长度够，有小写有大写，但没数字
print("密码 пароль 'abcDEFghij':", p.check("abcDEFghij"))
# 情况E：完全合格
print("密码 пароль 'Abc1234567':", p.check("Abc1234567"))

print("4. setter 演示 Демонстрация setter: ")
p.set_password("MyPass2026x")           # 手动设置一个新密码
print("当前密码 текущий пароль:", p.get_password())
print("检查结果 результат проверки:", p.check())   # 不传参数，检查字段里的密码