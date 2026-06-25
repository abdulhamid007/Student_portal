from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.core.management.base import BaseCommand

from accounts.models import CustomUser
from courses.models import Course


class Command(BaseCommand):
    """
    Loyihani sinab ko'rish uchun namunaviy ma'lumotlarni yaratadi:
    - Students / Teachers / Admins guruhlari va ularning permissionlari
    - Test foydalanuvchilar: admin, teacher, student
    - Bir nechta namunaviy course

    Ishlatish: python manage.py setup_demo_data
    """

    help = "Demo guruhlar, permissionlar va test foydalanuvchilarni yaratadi."

    def handle(self, *args, **options):
        # ---------- Guruhlar ----------
        students_group, _ = Group.objects.get_or_create(name="Students")
        teachers_group, _ = Group.objects.get_or_create(name="Teachers")
        admins_group, _ = Group.objects.get_or_create(name="Admins")

        ct = ContentType.objects.get_for_model(Course)
        add_perm = Permission.objects.get(content_type=ct, codename="add_course")
        change_perm = Permission.objects.get(content_type=ct, codename="change_course")
        delete_perm = Permission.objects.get(content_type=ct, codename="delete_course")
        view_perm = Permission.objects.get(content_type=ct, codename="view_course")

        teachers_group.permissions.set([add_perm, change_perm, delete_perm, view_perm])
        admins_group.permissions.set([add_perm, change_perm, delete_perm, view_perm])
        students_group.permissions.set([view_perm])

        self.stdout.write(self.style.SUCCESS("Guruhlar yaratildi: Students, Teachers, Admins"))

        # ---------- Superuser / Admin ----------
        if not CustomUser.objects.filter(email="admin@studentportal.local").exists():
            admin = CustomUser.objects.create_superuser(
                email="admin@studentportal.local",
                username="admin",
                password="Admin12345!",
                first_name="Admin",
                last_name="User",
            )
            admin.role = CustomUser.Role.ADMIN
            admin.save()
            admin.groups.add(admins_group)
            self.stdout.write(self.style.SUCCESS("Admin yaratildi: admin@studentportal.local / Admin12345!"))
        else:
            self.stdout.write("Admin allaqachon mavjud, o'tkazib yuborildi.")

        # ---------- Teacher ----------
        if not CustomUser.objects.filter(email="teacher@studentportal.local").exists():
            teacher = CustomUser.objects.create_user(
                email="teacher@studentportal.local",
                username="teacher1",
                password="Teacher123!",
                first_name="Olim",
                last_name="Yusupov",
                role=CustomUser.Role.TEACHER,
                phone_number="+998901112233",
            )
            teacher.groups.add(teachers_group)
            self.stdout.write(self.style.SUCCESS("Teacher yaratildi: teacher@studentportal.local / Teacher123!"))
        else:
            teacher = CustomUser.objects.get(email="teacher@studentportal.local")
            self.stdout.write("Teacher allaqachon mavjud, o'tkazib yuborildi.")

        # ---------- Student ----------
        if not CustomUser.objects.filter(email="student@studentportal.local").exists():
            student = CustomUser.objects.create_user(
                email="student@studentportal.local",
                username="student1",
                password="Student123!",
                first_name="Madina",
                last_name="Karimova",
                role=CustomUser.Role.STUDENT,
                phone_number="+998907778899",
            )
            student.groups.add(students_group)
            self.stdout.write(self.style.SUCCESS("Student yaratildi: student@studentportal.local / Student123!"))
        else:
            self.stdout.write("Student allaqachon mavjud, o'tkazib yuborildi.")

        # ---------- Namunaviy courselar ----------
        if not Course.objects.exists():
            Course.objects.create(
                title="Python asoslari",
                description="O'zgaruvchilar, sikllar, funksiyalar va asosiy sintaksis.",
                created_by=teacher,
            )
            Course.objects.create(
                title="Django bilan veb-dasturlash",
                description="Models, views, templates va REST API asoslari.",
                created_by=teacher,
            )
            self.stdout.write(self.style.SUCCESS("2 ta namunaviy course yaratildi."))
        else:
            self.stdout.write("Courselar allaqachon mavjud, o'tkazib yuborildi.")

        self.stdout.write(self.style.SUCCESS("\nTayyor! Endi 'python manage.py runserver' bilan ishga tushiring."))
