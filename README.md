# OOP in Python — Exercise Set 3

Three small object-oriented programming exercises in Python, covering encapsulation, inheritance, composition, and operator overloading.

## 1. `tamrin3-1.py` — Encapsulation & Inheritance

Models a programming course catalog (`ProgrammingLanguageCourse`) with private fields accessed through getters, and three subclasses (`PythonCourse`, `JavaCourse`, `PHPCourse`) that each override `get_prerequisites()` with language-specific requirements.

**Concepts:** private attributes (name mangling), getter methods, defensive copying (`get_days()` returns a copy, not a reference), method overriding.

## 2. `tamrin3-2.py` — Composition

A simple phone book system built from four composed classes: `Address`, `Person`, `Contact` (composed of a `Person` and an `Address`), and `PhoneBook` (a collection of `Contact` objects).

**Concepts:** object composition, `__str__` for readable output, consistent return types (`search_customer` returns either a `Contact` or `None` — never a mixed type).

## 3. `tamrin3-3.py` — Operator Overloading

A `ProductPrice` class representing a list of product prices, supporting full arithmetic between two instances or between an instance and a scalar (`+`, `-`, `*`, `/`, including reflected operators), plus element-wise comparison (`<`).

**Concepts:** dunder methods (`__add__`, `__radd__`, `__truediv__`, `__rtruediv__`, `__lt__`, `__len__`, `__repr__`), avoiding code duplication via a shared `_elem_op` helper, guarding against division by zero.

## Running

Each file is standalone:

```bash
python3 tamrin3-1.py
python3 tamrin3-2.py
python3 tamrin3-3.py
```

No external dependencies — standard library only.
