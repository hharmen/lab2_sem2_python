"""Модель задачи с валидацией и вычисляемыми свойствами"""
from datetime import datetime
from typing import Optional
from .descriptors import (
    NonEmptyStringDescriptor,
    PriorityDescriptor,
    StatusDescriptor,
    ElapsedTimeDescriptor,
)


class Task:
    """
    Модель задачи платформы обработки

    Атрибуты:
        id (int): Уникальный идентификатор (только чтение)
        description (str): Описание задачи (не пустое)
        priority (int): Приоритет от 1 (низкий) до 5 (высокий)
        status (str): Состояние: 'new', 'in_progress', 'done', 'failed'
        created_at (datetime): Время создания (только чтение)
        is_ready (bool): Готовность к выполнению (вычисляемое)
        elapsed_time (timedelta): Время с момента создания (non-data дескриптор)
    """

    description = NonEmptyStringDescriptor()
    priority = PriorityDescriptor()
    status = StatusDescriptor()
    elapsed_time = ElapsedTimeDescriptor()

    def __init__(
        self,
        task_id: int,
        description: str,
        priority: int,
        status: str = "new",
        created_at: Optional[datetime] = None,
    ):
        """
        Инициализация задачи

        Args:
            task_id: Уникальный идентификатор
            description: Описание задачи
            priority: Приоритет (1-5)
            status: Начальный статус (по умолчанию 'new')
            created_at: Время создания (если не указано, берётся текущее)
        """
        self._id = task_id
        self.description = description
        self.priority = priority
        self.status = status
        self._created_at = created_at or datetime.now()

    @property
    def id(self) -> int:
        """Уникальный идентификатор (только для чтения)"""
        return self._id

    @property
    def created_at(self) -> datetime:
        """Время создания задачи"""
        return self._created_at

    @property
    def is_ready(self) -> bool:
        """
        Вычисляемое свойство: задача готова к выполнению,
        если она в статусе 'new' и приоритет не ниже 3
        """
        return self.status == "new" and self.priority >= 3

    def __repr__(self) -> str:
        return (
            f"Task(id={self.id}, description={self.description!r}, "
            f"priority={self.priority}, status={self.status}, "
            f"created_at={self.created_at.isoformat()})"
        )
    
    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """Создаёт задачу из словаря с ключами id, description, priority, status."""
        return cls(
            task_id=data['id'],
            description=data.get('description', ''),
            priority=data.get('priority', 3),
            status=data.get('status', 'new'),
            created_at=data.get('created_at')
        )