from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

#Here, we see an enum being used to set the status of an issue
class IssueStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    CLOSED = "closed"

#Here, we see an enum being used to set the priority of an issue
class IssuePriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

#For creating an issue (POST request)
class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=5, max_length=2000)
    priority: IssuePriority = IssuePriority.MEDIUM

#For updating an issue (PATCH/PUT request)
class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=200)
    description: Optional[str] = Field(default=None, max_length=2000)
    priority: Optional[IssuePriority] = None
    status: Optional[IssueStatus] = None

#For viewing an issue (GET request)
class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    priority: IssuePriority
    status: IssueStatus