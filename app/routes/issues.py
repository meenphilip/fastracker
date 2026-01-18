import uuid
from fastapi import APIRouter, HTTPException, status
from app.schemas import IssueCreate, IssueUpdate, IssueOut
from app.storage import load_data, save_data

router = APIRouter(prefix="/api/v1/issues", tags=["issues"])


# TODO: Implement filtering by status, priority, etc.
@router.get("/", response_model=list[IssueOut])
async def get_issues():
    """Retrieve a list of all issues."""
    issues = load_data()
    return issues


# TODO: Implement pagination for large datasets
@router.post("", response_model=IssueOut, status_code=status.HTTP_201_CREATED)
def create_issue(payload: IssueCreate):
    """
    Create new issue
    The issue is persisted to data/issues.json
    """
    issues = load_data()

    issue = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority.value,
        "status": "open",
    }

    issues.append(issue)
    save_data(issues)

    return issue


@router.get("/{issue_id}", response_model=IssueOut)
async def get_issue(issue_id: str):
    """Retrieve a specific issue by its ID."""
    issues = load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")


# TODO: Implement partial updates using PATCH
@router.put("/{issue_id}", response_model=IssueOut)
async def update_issue(issue_id: str, payload: IssueUpdate):
    """Update an existing issue by its ID."""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            updated_issue = issue.copy()
            if payload.title is not None:
                updated_issue["title"] = payload.title
            if payload.description is not None:
                updated_issue["description"] = payload.description
            if payload.priority is not None:
                updated_issue["priority"] = payload.priority.value
            if payload.status is not None:
                updated_issue["status"] = payload.status.value

            issues[index] = updated_issue
            save_data(issues)
            return updated_issue

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")


# TODO: Implement soft delete instead of hard delete
@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_issue(issue_id: str):
    """Delete an issue by its ID."""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            issues.pop(index)
            save_data(issues)
            return

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")
