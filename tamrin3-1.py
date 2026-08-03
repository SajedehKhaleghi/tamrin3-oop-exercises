class ProgrammingLanguageCourse:
    def __init__(self, course_code, course_name, start_date, end_date,
                 level, fee, instructor):
        # فیلدها به صورت کپسوله شده (private)
        self.__course_code = course_code
        self.__course_name = course_name
        self.__start_date = start_date
        self.__end_date = end_date
        self.__level = level
        self.__fee = fee
        self.__instructor = instructor
        # لیست روزها در سازنده به صورت لیست خالی تعریف می‌شود
        self.__days = []

    # متد افزودن روز (add_Day)
    def add_Day(self, day):
        self.__days.append(day)

    # متدهای دسترسی (getters) برای خواندن اطلاعات (کپسوله‌سازی)
    def get_course_code(self):
        return self.__course_code

    def get_course_name(self):
        return self.__course_name

    def get_start_date(self):
        return self.__start_date

    def get_end_date(self):
        return self.__end_date

    def get_level(self):
        return self.__level

    def get_fee(self):
        return self.__fee

    def get_instructor(self):
        return self.__instructor

    def get_days(self):
        return list(self.__days)  # بازگردانی کپی از لیست، نه رفرنس مستقیم

    # متدی که کلاس‌های فرزند باید override کنن (polymorphism)
    def get_prerequisites(self):
        return "No prerequisites specified"

    # متد نمایشی برای خلاصه دوره
    def summary(self):
        return {
            "code": self.get_course_code(),
            "name": self.get_course_name(),
            "level": self.get_level(),
            "instructor": self.get_instructor(),
            "fee": self.get_fee(),
            "days": self.get_days(),
            "start": self.get_start_date(),
            "end": self.get_end_date(),
            "prerequisites": self.get_prerequisites()
        }


# کلاس‌های فرزند: هرکدوم رفتار/اطلاعات اختصاصی خودشون رو دارن
class PythonCourse(ProgrammingLanguageCourse):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.recommended_libraries = ["numpy", "pandas", "django"]

    def get_prerequisites(self):
        return "Basic understanding of variables and loops"


class JavaCourse(ProgrammingLanguageCourse):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.required_jdk_version = 17

    def get_prerequisites(self):
        return f"JDK {self.required_jdk_version}+ installed, basic OOP knowledge"


class PHPCourse(ProgrammingLanguageCourse):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.requires_server = "Apache or Nginx with PHP support"

    def get_prerequisites(self):
        return f"{self.requires_server}, basic HTML/CSS"


# ساخت نمونه‌ها: دو نمونه از هر کلاس (Basic و Advanced)
courses = []

# Python Basic
p1 = PythonCourse("PY101", "Python", "2026-03-01", "2026-04-15", "Basic", 2000000, "ostad A")
p1.add_Day("Saturday")
p1.add_Day("Monday")
courses.append(p1)

# Python Advanced
p2 = PythonCourse("PY201", "Python", "2026-05-01", "2026-06-15", "Advanced", 3500000, "ostad B")
p2.add_Day("Tuesday")
p2.add_Day("Thursday")
courses.append(p2)

# Java Basic
j1 = JavaCourse("JV101", "Java", "2026-03-05", "2026-04-20", "Basic", 2200000, "ostad C")
j1.add_Day("Sunday")
j1.add_Day("Wednesday")
courses.append(j1)

# Java Advanced
j2 = JavaCourse("JV201", "Java", "2026-05-10", "2026-06-25", "Advanced", 3800000, "ostad D")
j2.add_Day("Monday")
j2.add_Day("Thursday")
courses.append(j2)

# PHP Basic
h1 = PHPCourse("PH101", "PHP", "2026-03-10", "2026-04-25", "Basic", 1800000, "ostad E")
h1.add_Day("Saturday")
h1.add_Day("Wednesday")
courses.append(h1)

# PHP Advanced
h2 = PHPCourse("PH201", "PHP", "2026-05-15", "2026-06-30", "Advanced", 3000000, "ostad F")
h2.add_Day("Tuesday")
h2.add_Day("Friday")
courses.append(h2)


# نمایش لیست دوره‌ها (خلاصه اطلاعات خواسته‌شده + پیش‌نیاز اختصاصی هر زبان)
for c in courses:
    s = c.summary()
    print(f"code: {s['code']}, name: {s['name']}, level: {s['level']}, "
          f"instructor: {s['instructor']}, fee: {s['fee']}, days: {s['days']}, "
          f"prerequisites: {s['prerequisites']}")
