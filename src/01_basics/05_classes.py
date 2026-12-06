"""
CLASSES — plain-words notes

A class bundles data + methods together.
The class and every object each have their own namespace (dict).

Quick contents: class vs instance, __new__/__init__, access modifiers,
               inheritance, multiple inheritance, dataclass,
               static/class methods, abstract classes
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Self, override

# ══════════════ 1. CLASS VS INSTANCE ══════════════

# Class attribute    → shared by every object (stored on the class).
# Instance attribute → one copy per object (stored on the object).


class Player:
    skills = ["kick", "jump-attack"]  # shared list!
    _instance = None

    # __new__ runs FIRST and creates the object. Use it for singleton/factory.
    def __new__(cls) -> Self:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    # __init__ runs AFTER, on the created object. Use it to set up data.
    def __init__(self):
        self.instance_skills = ["fire", "roll up"]  # per object


player1 = Player()
print(player1.skills)  # → ['kick', 'jump-attack']
print(player1.instance_skills)  # → ['fire', 'roll up']

# 👉 Appending to a class list changes it for everyone.
player1.skills.append("karate")
player2 = Player()
print(player2.skills)  # → ['kick', 'jump-attack', 'karate']

# 👉 object.__dict__ = instance namespace
# 👉 Class.__dict__  = class namespace

# ══════════════ 2. ACCESS MODIFIERS ══════════════

# _name  → "protected"  (just a convention: don't touch from outside)
# __name → "private"    (Python renames it, harder to reach by accident)

# ══════════════ 3. INHERITANCE ══════════════


class BaseClass:
    def __init__(self, name: str) -> None:
        self._name = name

    def greeting(self):
        print("Hello sir")


class DerivedClass(BaseClass):
    # 👉 No special keyword to override. Methods are virtual by default.
    def greeting(self):
        print(f"Hello {self._name}, good morning")


d = DerivedClass(name="Python")
d.greeting()  # → Hello Python, good morning

# ══════════════ 4. MULTIPLE INHERITANCE ══════════════


class Base1:
    def say_hello(self):
        print("Hello boss")


class Base2:
    def greeting(self):
        print("Good morning boss")


class Derived(Base1, Base2):
    pass


dd = Derived()
dd.greeting()  # → Good morning boss
dd.say_hello()  # → Hello boss
# 👉 Python checks Derived first, then parents left to right.

# ══════════════ 5. @dataclass ══════════════

# Like a struct. Auto-creates __init__, __repr__, __eq__.


@dataclass
class Employee:
    name: str
    dept: str
    salary: int


print(Employee(name="Python", dept="IT", salary=0))
# → Employee(name='Python', dept='IT', salary=0)

# ══════════════ 6. @staticmethod ══════════════

# No self, no cls. Just a normal function living inside the class.


class Math:
    @staticmethod
    def add(a, b):
        return a + b


print(Math.add(2, 2))  # → 4

# ══════════════ 7. @classmethod ══════════════

# Gets cls (the class) instead of self. Great for "build from X" helpers.


class User:
    def __init__(self, name: str, age: int):
        self.name = name.strip()
        self.age = age

    def details(self):
        return f"Name: {self.name}, Age: {self.age}"

    @classmethod
    def from_string(cls, data: str):
        name, age = data.split(",")
        return cls(name, int(age))


print(User.from_string("Python, 35").details())  # → Name: Python, Age: 35

# ══════════════ 8. ABSTRACT CLASSES ══════════════

# A template. Children MUST implement every @abstractmethod.


class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass


class Dog(Animal):
    @override
    def speak(self):
        print("Bark Bark")


Dog().speak()  # → Bark Bark
