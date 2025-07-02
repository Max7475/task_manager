from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Date,func
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    Nom = Column(String(255), nullable=False)
    Prenom = Column(String(255), nullable=False)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hashed_password = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    tasks = relationship("Task", back_populates="owner", cascade="all, delete", passive_deletes=True)
    comments = relationship("TaskComment", back_populates="user")

class Priority(Base):
    __tablename__ = "priorities"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)
    # Ajout de la relation manquante
    tasks = relationship("Task", back_populates="priority")

class Status(Base):
    __tablename__ = "statuses"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    # Ajout de la relation manquante
    tasks = relationship("Task", back_populates="status")

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime, nullable=True)
    due_date = Column(Date, nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    priority_id = Column(Integer, ForeignKey("priorities.id"), nullable=True, default=None)
    status_id = Column(Integer, ForeignKey("statuses.id"), nullable=True, default=None)
    
    owner = relationship("User", back_populates="tasks")
    priority = relationship("Priority", back_populates="tasks", lazy="joined")
    status = relationship("Status", back_populates="tasks", lazy="joined")
    comments = relationship("TaskComment", back_populates="task", cascade="all, delete", passive_deletes=True)

class TaskComment(Base):
    __tablename__ = "task_comments"
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    task_id = Column(Integer, ForeignKey("tasks.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    
    task = relationship("Task", back_populates="comments")
    user = relationship("User", back_populates="comments")