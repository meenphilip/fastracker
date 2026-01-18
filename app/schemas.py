from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


# Enums for issue status and priority
class IssueStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"


# Pydantic models for issue creation and update
class IssuePriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


# Pydantic models for issue creation and update
class IssueCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=5, max_length=1000)
    priority: IssuePriority = IssuePriority.medium


# Model for updating an issue
class IssueUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=100)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: Optional[IssueStatus] = None
    priority: Optional[IssuePriority] = None


# Model for response issue data
class IssueOut(BaseModel):
    id: str
    title: str
    description: str
    status: IssueStatus
    priority: IssuePriority
