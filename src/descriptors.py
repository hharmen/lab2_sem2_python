from datetime import datetime
from typing import Any

class NonEmptyStringDescriptor:
    """Data descriptor для непустых строк."""
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, "")

    def __set__(self, obj, value):
        if not isinstance(value, str):
            raise TypeError(f"{self.private_name[1:]} должен быть строкой (КАК МОЖНО ИМЯ СДЕЛАТЬ НЕ СТРОКОЙ)")
        if not value.strip():
            raise ValueError(f"{self.private_name[1:]} Не должен быть пустым (ТЕБЯ НИКАК НЕ ЗОВУТ???)")
        setattr(obj, self.private_name, value.strip())

    def __delete__(self, obj):
        raise AttributeError(f"Нельзя удалить атрибут {self.private_name[1:]}")


class PriorityDescriptor:
    """Data descriptor для приоритета (1..5)."""
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, 1)

    def __set__(self, obj, value):
        if not isinstance(value, int):
            raise TypeError("Приоритет должен быть числом (А ЧЕМ ЕЩЕ ЕГО ДЕЛАТЬ??)")
        if not (1 <= value <= 5):
            raise ValueError("Приоритет должен быть 1-5")
        setattr(obj, self.private_name, value)


class StatusDescriptor:
    """Data descriptor для статуса задачи."""
    ALLOWED_STATUSES = {'new', 'in_progress', 'done', 'failed'}

    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, 'new')

    def __set__(self, obj, value):
        if value not in self.ALLOWED_STATUSES:
            raise ValueError(f"Статус должен быть одним из {self.ALLOWED_STATUSES}, получено {value} (НИЧЕГО БОЛЬШЕ НЕЛЬЗЯ)")
        setattr(obj, self.private_name, value)


class ElapsedTimeDescriptor:
    """
    Non-data descriptor – возвращает время, прошедшее с момента создания задачи.
    Если в экземпляре есть атрибут 'elapsed_time', он перекрывает этот дескриптор.
    """
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        if obj.created_at is None:
            return None
        return datetime.now() - obj.created_at