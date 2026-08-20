import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','fbvproject.settings')
import django
django.setup()
from testapp.models import Employee
from faker import Faker
from random import *
faker=Faker()
def populate(n):
    for i in range(n):
        feno=randint(1001,9999)
        fname =faker.name()
        fsal=randint(10000,20000)
        faddr=faker.city()
        emp_record=Employee.objects.get_or_create(
            eno=feno,
            ename=fname,
            esal=fsal,
            eaddr=faddr,
        )
n=int(input("Enter nuber of employee:"))
populate(n)
print(f"{n} record inserted successfully")
