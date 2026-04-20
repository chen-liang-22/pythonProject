"""
工作流模型
类比 Java: WorkflowDefinition.java, WorkflowTask.java
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class WorkflowDefinition(Base):
    """
    工作流定义模型

    类比 Java:
    public class WorkflowDefinition extends TenantEntity {
        private String definitionCode;
        private String definitionName;
        private String bizType;
        private Integer version;
        private String status;
    }
    """
    __tablename__ = "oa_workflow_definition"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    create_by: Mapped[int] = mapped_column(Integer, nullable=True)
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=True)
    update_by: Mapped[int] = mapped_column(Integer, nullable=True)
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=True)
    deleted: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    remark: Mapped[str] = mapped_column(String(500), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)

    definition_code: Mapped[str] = mapped_column(String(50), nullable=True)
    definition_name: Mapped[str] = mapped_column(String(100), nullable=True)
    biz_type: Mapped[str] = mapped_column(String(20), nullable=True)  # LEAVE, EXPENSE等
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="ENABLE", nullable=True)


class WorkflowInstance(Base):
    """工作流实例"""
    __tablename__ = "oa_workflow_instance"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    create_by: Mapped[int] = mapped_column(Integer, nullable=True)
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=True)
    update_by: Mapped[int] = mapped_column(Integer, nullable=True)
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=True)
    deleted: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    remark: Mapped[str] = mapped_column(String(500), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)

    definition_id: Mapped[int] = mapped_column(Integer, nullable=False)
    biz_id: Mapped[int] = mapped_column(Integer, nullable=True)  # 业务表ID
    biz_type: Mapped[str] = mapped_column(String(20), nullable=True)
    applicant_id: Mapped[int] = mapped_column(Integer, nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="RUNNING", nullable=True)  # RUNNING, FINISHED, CANCELED


class WorkflowTask(Base):
    """
    工作流任务模型

    类比 Java:
    public class WorkflowTask extends TenantEntity {
        private Long instanceId;
        private String taskName;
        private Long assigneeId;
        private String actionStatus;
        private String nodeKey;
    }
    """
    __tablename__ = "oa_workflow_task"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    create_by: Mapped[int] = mapped_column(Integer, nullable=True)
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=True)
    update_by: Mapped[int] = mapped_column(Integer, nullable=True)
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=True)
    deleted: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    remark: Mapped[str] = mapped_column(String(500), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)

    instance_id: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    task_name: Mapped[str] = mapped_column(String(100), nullable=True)
    assignee_id: Mapped[int] = mapped_column(Integer, nullable=True)
    action_status: Mapped[str] = mapped_column(String(20), default="PENDING", nullable=True)  # PENDING, APPROVED, REJECTED
    node_key: Mapped[str] = mapped_column(String(50), nullable=True)
    action_time: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    comment: Mapped[str] = mapped_column(String(500), nullable=True)
