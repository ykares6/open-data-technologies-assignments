import json   # 导入json模块，用来读写json文件

# 学生类 
class Student:
    """学生类 Класс студента"""

    def __init__(self, id, surname, name, patronymic, birth_date,
                 address, phone, faculty, course, group, avg_grade):
        # 构造函数：11个字段一次传进来
        self.id = id                  # 字段1：学号 ID
        self.surname = surname        # 字段2：姓 фамилия
        self.name = name              # 字段3：名 имя
        self.patronymic = patronymic  # 字段4：父称 отчество
        self.birth_date = birth_date  # 字段5：出生日期 дата рождения 字符串
        self.address = address        # 字段6：地址 адрес
        self.phone = phone            # 字段7：电话 телефон
        self.faculty = faculty        # 字段8：学院 факультет
        self.course = course          # 字段9：年级 курс 整数
        self.group = group            # 字段10：班级 группа
        self.avg_grade = avg_grade    # 字段11：平均分 средний балл

    # 11个字段读取方法 Методы чтения полей
    def get_id(self): return self.id
    def get_surname(self): return self.surname
    def get_name(self): return self.name
    def get_patronymic(self): return self.patronymic
    def get_birth_date(self): return self.birth_date
    def get_address(self): return self.address
    def get_phone(self): return self.phone
    def get_faculty(self): return self.faculty
    def get_course(self): return self.course
    def get_group(self): return self.group
    def get_avg_grade(self): return self.avg_grade

    # 11个字段修改方法 Методы изменения полей
    def set_id(self, v): self.id = v
    def set_surname(self, v): self.surname = v
    def set_name(self, v): self.name = v
    def set_patronymic(self, v): self.patronymic = v
    def set_birth_date(self, v): self.birth_date = v
    def set_address(self, v): self.address = v
    def set_phone(self, v): self.phone = v
    def set_faculty(self, v): self.faculty = v
    def set_course(self, v): self.course = v
    def set_group(self, v): self.group = v
    def set_avg_grade(self, v): self.avg_grade = v

    #全名 ФИО 
    def full_name(self):
        # 把 姓 名 父称 拼起来，方便打印
        return self.surname + " " + self.name + " " + self.patronymic

    # 奖学金 Стипендия
    def scholarship(self):
        # 按平均分算奖学金
        if self.avg_grade >= 4.5:      # 4.5 及以上
            return 6000         # 提高奖学金
        elif self.avg_grade >= 4.0:    # 4.0到4.49
            return 3000           # 普通奖学金
        else:              # 低 4.0
            return 0           # 无奖学金

    #打印一名学生 Вывод одного студента
    def show(self):
        print("ID:", self.id,
              "| 姓名 ФИО:", self.full_name(),
              "| 出生 дата рождения:", self.birth_date,
              "| 学院 факультет:", self.faculty,
              "| 年级 курс:", self.course,
              "| 班级 группа:", self.group,
              "| 平均分 средний балл:", self.avg_grade,
              "| 奖学金 стипендия:", self.scholarship())

    # 转字典，JSON导出用 Преобразование в словарь
    def to_dict(self):
        # 把11个字段装进一个字典，json模块能直接存
        return {
            "id": self.id,
            "surname": self.surname,
            "name": self.name,
            "patronymic": self.patronymic,
            "birth_date": self.birth_date,
            "address": self.address,
            "phone": self.phone,
            "faculty": self.faculty,
            "course": self.course,
            "group": self.group,
            "avg_grade": self.avg_grade
        }

    # 从字典还原对象，JSON导入用Восстановление из словаря
    @staticmethod  #表示这方法不依赖某个具体对象，直接用Student.from_dict(d)调用
    def from_dict(d):
        return Student(d["id"], d["surname"], d["name"], d["patronymic"],
                       d["birth_date"], d["address"], d["phone"],
                       d["faculty"], d["course"], d["group"], d["avg_grade"])


# 学生数组管理器
class StudentList:
    """学生列表类 Класс списка студентов"""

    def __init__(self):
        self.students = []   # 空列表，装所有学生

    # 加入学生 Добавление студента
    def add(self, student):
        self.students.append(student)   # 加到列表末尾
        print("已添加 студент добавлен:", student.surname, student.name)

    # 打印全部学生 Вывод всех студентов
    def show_all(self):
        for s in self.students:   # 遍历列表
            s.show()

    # a) 指定学院 Студенты заданного факультета
    def find_by_faculty(self, faculty):
        result = []             # 准备装结果
        for s in self.students:        # 遍历所有学生
            if s.faculty == faculty:      # 学院匹配
                result.append(s)       # 加入结果
        return result

    # b) 按学院+年级分组 По факультетам и курсам
    def group_by_faculty_and_course(self):
        result = {}         # 空字典装分组
        for s in self.students:        # 遍历每个学生
            key = s.faculty + "-" + str(s.course)   # 键 = 学院-年级
            if key not in result:         # 这个键还没出现过
                result[key] = []          # 先建一个空列表
            result[key].append(s)         # 把学生放进对应列表
        return result

    # c) 某年之后出生 Родившиеся после заданного года
    def find_born_after(self, year):
        result = []             # 准备装结果
        for s in self.students:         # 遍历每个学生
            birth_year = int(s.birth_date[:4])   # 取日期字符串前4位，转成整数
            if birth_year > year:        # 出生年大于给定年
                result.append(s)         # 加入结果
        return result

    #  d) 指定班级 Студенты заданной группы
    def find_by_group(self, group):
        result = []             # 准备装结果
        for s in self.students:           # 遍历每个学生
            if s.group == group:             # 班级匹配
                result.append(s)             # 加入结果
        return result

    # JSON导出  Экспорт в JSON
    def export_json(self, filename):
        data = []          # 准备装所有学生的字典
        for s in self.students:
            data.append(s.to_dict())       # 每个学生转字典
        # open打开文件：w表示写，encoding utf-8保证俄语不乱码
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            # ensure_ascii=False 让俄语直接显示，indent=2让文件有缩进好看
        print("已导出 экспортировано", len(data), "个学生 в файл", filename)

    # JSON导入   Импорт из JSON 
    def import_json(self, filename):
        with open(filename, "r", encoding="utf-8") as f:
        # open打开文件：r表示读，encoding utf-8
            data = json.load(f)          # 读出列表，每个元素是字典
        self.students = []          # 清空现有列表
        for d in data:          # 遍历每个字典
            self.students.append(Student.from_dict(d))   # 字典还原成学生对象
        print("已导入 импортировано", len(self.students), "个学生 из файла", filename)


# 演示 Демонстрация

print("1. 创建学生列表 Создание списка")
sl = StudentList()   # 创建一个空的学生列表

# 造6个学生，按顺序传11个参数
sl.add(Student(933322, "Басан", "Владислав", "Евгеньевич", "2005-03-15",
               "ул. Ленина 1", "+79001112233", "Экономика", 1, "ДЭ-1", 4.8))
sl.add(Student(882528, "Воротник", "Алина", "Дмитриевна", "2006-07-22",
               "ул. Мира 5", "+79004445566", "Экономика", 1, "ДЭ-1", 4.2))
sl.add(Student(813789, "Гаврилов", "Фёдор", "Романович", "2005-11-05",
               "ул. Гагарина 3", "+79007778899", "Экономика", 1, "ДЭ-1", 4.5))
sl.add(Student(449165, "Гришин", "Артем", "Витальевич", "2004-01-10",
               "ул. Пушкина 7", "+79001231234", "Экономика", 2, "ДЭ-2", 3.5))
sl.add(Student(397498, "Дубровин", "Максим", "Иванович", "2003-09-18",
               "ул. Чехова 9", "+79005675678", "Экономика", 2, "ДЭ-2", 4.9))
sl.add(Student(869994, "Жбаков", "Андрей", "Алексеевич", "2006-05-30",
               "ул. Толстого 2", "+79009011223", "Экономика", 2, "ДЭ-2", 4.0))


print("2. 全部学生 Все студенты ")
sl.show_all()

print("3. a) 经济系学生 Студенты факультета Экономика")
# 现在所有学生都是经济系的，所以会打印全部 6 个
for s in sl.find_by_faculty("Экономика"):
    print("ID:", s.id, "|", s.full_name())

print("4. b) 按学院和年级分组 По факультетам и курсам")
groups = sl.group_by_faculty_and_course()   # 拿到字典
for key in groups:             # 遍历每个键
    print(key + ":")             # 打印组名 (如 Экономика-1)
    for s in groups[key]:            # 遍历这组的学生
        print("  ", s.surname, s.name)

print("5. c) 2004 年之后出生 Родившиеся после 2004")
for s in sl.find_born_after(2004):
    print("ID:", s.id, "|", s.full_name(), "| 出生 год:", s.birth_date)

print("6. d) ДЭ-1 班学生 Студенты группы ДЭ-1")
for s in sl.find_by_group("ДЭ-1"):
    print("ID:", s.id, "|", s.full_name())

print("7. JSON 导出 Экспорт в JSON")
sl.export_json("students.json")     # 导出到当前目录的students.json

print("8. JSON 导入 Импорт из JSON")
sl2 = StudentList()           # 新建一个空列表
sl2.import_json("students.json")     # 从文件读回来
print("验证第一个学生 проверка первого студента:")
sl2.students[0].show()         # 打印第一个，确认数据没丢
