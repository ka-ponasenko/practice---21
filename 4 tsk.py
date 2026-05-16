import json
from datetime import datetime


class Teacher:
    """Class representing a teacher."""
    
    def __init__(self, name: str, degree: str) -> None:
        """Initialize teacher.
        
        Args:
            name: Teacher's full name.
            degree: Academic degree.
        """
        self.__name = name
        self.__degree = degree
    
    def get_name(self) -> str:
        """Get teacher's name."""
        return self.__name
    
    def get_degree(self) -> str:
        """Get teacher's degree."""
        return self.__degree
    
    def __str__(self) -> str:
        return f"{self.__degree} {self.__name}"


class Subject:
    """Class representing an academic subject."""
    
    def __init__(self, code: str, name: str, teacher: Teacher) -> None:
        """Initialize subject.
        
        Args:
            code: Subject code.
            name: Subject name.
            teacher: Teacher object.
        """
        self.__code = code
        self.__name = name
        self.__teacher = teacher
    
    def get_code(self) -> str:
        """Get subject code."""
        return self.__code
    
    def get_name(self) -> str:
        """Get subject name."""
        return self.__name
    
    def get_teacher(self) -> Teacher:
        """Get subject teacher."""
        return self.__teacher
    
    def __str__(self) -> str:
        return self.__name


class Lesson:
    """Class representing a single lesson."""
    
    def __init__(self, time: str, subject: Subject, room: str) -> None:
        """Initialize lesson.
        
        Args:
            time: Lesson time.
            subject: Subject object.
            room: Classroom number.
        """
        self.__time = time
        self.__subject = subject
        self.__room = room
    
    def get_time(self) -> str:
        """Get lesson time."""
        return self.__time
    
    def get_subject(self) -> Subject:
        """Get lesson subject."""
        return self.__subject
    
    def get_room(self) -> str:
        """Get classroom number."""
        return self.__room
    
    def __str__(self) -> str:
        return f"{self.__time} | {self.__subject.get_name()} | {self.__room} | {self.__subject.get_teacher().get_name()}"


class Group:
    """Class representing a student group."""
    
    def __init__(self, code: str, faculty: str, course: int) -> None:
        """Initialize group.
        
        Args:
            code: Group code.
            faculty: Faculty name.
            course: Year of study.
        """
        self.__code = code
        self.__faculty = faculty
        self.__course = course
    
    def get_code(self) -> str:
        """Get group code."""
        return self.__code
    
    def get_faculty(self) -> str:
        """Get faculty name."""
        return self.__faculty
    
    def get_course(self) -> int:
        """Get course number."""
        return self.__course
    
    def __str__(self) -> str:
        return f"{self.__code} ({self.__faculty}, {self.__course} курс)"


class Schedule:
    """Class representing a group schedule."""
    
    def __init__(self, group: Group) -> None:
        """Initialize schedule.
        
        Args:
            group: Group object.
        """
        self.__group = group
        self.__lessons = []  
    
    def add_lesson(self, day: str, lesson: Lesson) -> None:
        """Add a lesson to the schedule.
        
        Args:
            day: Day of week.
            lesson: Lesson object.
        """
        self.__lessons.append((day, lesson))
    
    def get_group(self) -> Group:
        """Get the group."""
        return self.__group
    
    def get_lessons_by_day(self, day: str) -> list:
        """Get all lessons for a specific day.
        
        Args:
            day: Day of week.
        
        Returns:
            List of lessons on that day.
        """
        return [lesson for d, lesson in self.__lessons if d == day]
    
    def display(self) -> None:
        """Display the schedule for the group."""
        days_order = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота"]
        
        print("\n" + "=" * 70)
        print(f"РАСПИСАНИЕ ГРУППЫ {self.__group}")
        print(f"Семестр: осень {datetime.now().year}")
        print("=" * 70)
        
        for day in days_order:
            lessons = self.get_lessons_by_day(day)
            print(f"\n{day}:")
            if lessons:
                for lesson in lessons:
                    print(f"  {lesson}")
            else:
                print("  Пар нет")
        
        print("\n" + "=" * 70)


class ScheduleLoader:
    """Class for loading schedule data from JSON file."""
    
    @staticmethod
    def load(filename: str) -> dict:
        """Load all schedules from JSON file.
        
        Args:
            filename: Path to JSON file.
        
        Returns:
            Dictionary of Schedule objects by group code.
        """
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        teachers = {}
        for name, degree in data["teachers"].items():
            teachers[name] = Teacher(name, degree)
        
        subjects = {}
        for code, info in data["subjects"].items():
            teacher = teachers[info["teacher"]]
            subjects[code] = Subject(code, info["name"], teacher)
        
        groups = {}
        for code, info in data["groups"].items():
            groups[code] = Group(code, info["faculty"], info["course"])
        
        schedules = {}
        for group_code, lessons_data in data["schedule"].items():
            if group_code not in groups:
                continue
            
            schedule = Schedule(groups[group_code])
            
            for lesson_info in lessons_data:
                subject = subjects.get(lesson_info["subject"])
                if subject:
                    lesson = Lesson(lesson_info["time"], subject, lesson_info["room"])
                    schedule.add_lesson(lesson_info["day"], lesson)
            
            schedules[group_code] = schedule
        
        return schedules


def main() -> None:
    """Main function."""
    print("=" * 70)
    print("УНИВЕРСИТЕТСКОЕ РАСПИСАНИЕ")
    print("=" * 70)
    
    try:
        schedules = ScheduleLoader.load("schedule_data.json")
        
        print("\nДоступные группы:")
        for code in schedules.keys():
            print(f"  • {code}")
        
        group_code = input(f"\nВведите код группы (например, ИНФ-101): ").strip()
        
        if group_code not in schedules:
            print(f"Группа {group_code} не найдена. Показано расписание ИНФ-101")
            group_code = "ИНФ-101"
        
        schedules[group_code].display()
        
    except FileNotFoundError:
        print("Ошибка: Файл schedule_data.json не найден!")
    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()