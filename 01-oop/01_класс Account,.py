class Account:
    """银行账户类 Класс банковского счёта"""

    def __init__(self, surname, number, percent, open_date, amount):  # 构造函数，创建对象时自动调用，给 5 个字段赋值
        self.surname = surname        # 字段1户主姓氏 
        self.number = number         # 字段2账号
        self.percent = percent        # 字段3年利率
        self.open_date = open_date   # 字段4开户日期 
        self.amount = amount       # 字段5余额

    #字段读取方法Методы для работы с полями
    def get_surname(self):          # 读姓氏
        return self.surname
    def get_number(self):            # 读账号
        return self.number
    def get_percent(self):          # 读利率
        return self.percent
    def get_open_date(self):          # 读开户日期
        return self.open_date
    def get_amount(self):          # 读余额
        return self.amount
    def set_surname(self, new_surname):  # 改姓氏
        self.surname = new_surname

    # 业务操作 Бизнес-операции
    def change_owner(self, new_surname):   #换户主
        self.surname = new_surname
        print("户主已更换为 Владелец изменён:", new_surname)

    def withdraw(self, money):         # 取款
        if money > self.amount:       # 取的比余额多
            print("余额不足 Недостаточно средств")
            return           # 直接结束，不扣钱
        self.amount = self.amount - money
        print("取款成功 Снято:", money, "余额 Баланс:", self.amount)

    def deposit(self, money):       # 存款
        self.amount = self.amount + money
        print("存款成功 Пополнено:", money, "余额 Баланс:", self.amount)

    def add_percent(self):    # 计息 
        bonus = self.amount * self.percent / 100
        self.amount = self.amount + bonus
        print("计息 Начислено:", round(bonus, 2), "余额 Баланс:", round(self.amount, 2))

    def to_dollars(self, rate):     # 转美元 
        dollars = self.amount / rate
        print("折合美元 В долларах:", round(dollars, 2))
        return dollars

    def show(self):      #打印全部信息
        print("---")
        print("户主 Владелец:", self.surname)
        print("账号 Номер счёта:", self.number)
        print("利率 Процент:", self.percent)
        print("开户日期 Дата открытия:", self.open_date)
        print("余额 Сумма:", self.amount)
        print("---")


#演示
acc = Account("Иванов", "40817810099910004312", 5, "2026-09-01", 10000)
acc.show()
acc.change_owner("Петров")
acc.deposit(5000)       #存
acc.withdraw(3000)      #取
acc.withdraw(100000)      #故意超额看余额不足会不会触发
acc.add_percent()
acc.to_dollars(90)
acc.show()