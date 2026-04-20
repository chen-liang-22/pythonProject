"""
工作流服务
类比 Java: WorkflowService.java

Java原版:
@Service
public class WorkflowService {
    public List<WorkflowDefinition> listDefinitions() { ... }
    public List<WorkflowTask> listTodoTasks() { ... }
    public Map<String, Object> handleTask(WorkflowActionRequest request) { ... }
}
"""
from datetime import datetime
from sqlalchemy.orm import Session

from app.models.workflow import WorkflowDefinition, WorkflowTask, WorkflowInstance
from app.schemas.response import ApiResponse


class WorkflowService:
    """工作流服务"""

    def list_definitions(self, db: Session, tenant_id: str) -> list:
        """
        获取工作流定义列表

        类比 Java:
        public List<WorkflowDefinition> listDefinitions() { ... }
        """
        definitions = db.query(WorkflowDefinition).filter(
            WorkflowDefinition.tenant_id == tenant_id,
            WorkflowDefinition.deleted == 0,
            WorkflowDefinition.status == "ENABLE"
        ).all()

        return definitions

    def list_todo_tasks(self, db: Session, tenant_id: str, user_id: int) -> list:
        """
        获取待办任务列表

        类比 Java:
        public List<WorkflowTask> listTodoTasks() { ... }
        """
        tasks = db.query(WorkflowTask).filter(
            WorkflowTask.tenant_id == tenant_id,
            WorkflowTask.assignee_id == user_id,
            WorkflowTask.action_status == "PENDING",
            WorkflowTask.deleted == 0
        ).all()

        return tasks

    def handle_task(self, db: Session, tenant_id: str, user_id: int, request: dict) -> dict:
        """
        处理任务

        类比 Java:
        public Map<String, Object> handleTask(WorkflowActionRequest request) { ... }
        """
        task_id = request.get("taskId")
        action = request.get("action")  # APPROVED, REJECTED
        comment = request.get("comment", "")

        # 查询任务
        task = db.query(WorkflowTask).filter(
            WorkflowTask.tenant_id == tenant_id,
            WorkflowTask.id == task_id,
            WorkflowTask.deleted == 0
        ).first()

        if not task:
            return {"taskId": task_id, "status": "FAILED", "message": "任务不存在"}

        # 更新任务状态
        task.action_status = action
        task.action_time = datetime.now()
        task.comment = comment
        task.update_by = user_id
        task.update_time = datetime.now()

        db.commit()

        return {
            "taskId": task_id,
            "action": action,
            "comment": comment,
            "status": "SUCCESS"
        }


workflow_service = WorkflowService()
