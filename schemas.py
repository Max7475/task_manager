from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional



#Priority
class PriorityCreate(BaseModel):
    name: str

class PriorityRead(BaseModel):
    id : int
    name: str

    class Config:
        from_attributes = True

class PriorityUpdate(BaseModel):
    name: Optional[str] = None


#status

class StatusCreate(BaseModel):
    name: str

class StatusRead(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True

class StatusUpdate(BaseModel):
    name: Optional[str] = None
    
#user
#create
class UserCreate(BaseModel):
    Nom: str
    Prenom: str
    username: str
    email: EmailStr
    password: str

#read
class UserRead(BaseModel):
    id: int
    Nom: str
    Prenom: str
    email: EmailStr
    created_at: datetime

    class config:
        from_attributes = True

#update
class UserUpdate(BaseModel):
    Nom:Optional[str] = None
    Prenom: Optional[str] = None
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None




#Task
#create
class TaskCreate(BaseModel):
    title: str
    description: Optional[str]= None
    created_at: Optional[datetime]= None
    due_date: Optional[datetime]= None
    priority_id: Optional[int]= None
    status_id: Optional[int]= None
    
#read
class TaskRead(BaseModel):
    id: int
    title: str
    description:Optional[str]
    due_date: Optional[datetime]
    priority: Optional[PriorityRead]
    status: Optional[StatusRead]
    owner_id:int 
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
#update
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    priority_id: Optional[int] = None
    status_id: Optional[int] = None


#taskcomment
#create
class TaskCommentCreate(BaseModel):
    content: str
    created_at: datetime
    task_id: int
    user_id: int

#read
class TaskCommentRead(BaseModel):
    id: int
    content: str
    user_id:int
    task_id:int
    created_at: datetime

    class Config:
        from_attributes = True

#update
class TaskCommentUpdate(BaseModel):
    content: Optional[str] = None





