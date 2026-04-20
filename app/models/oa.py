"""
OA业务模型
类比 Java: DailyReport.java, LeaveRequest.java
"""
from datetime import datetime, date
from decimal import Decimal
from sqlalchemy import Column, Integer, String, DateTime, Date, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class DailyReport(Base):
    """
    日报表模型

    类比 Java:
    @Data
    @EqualsAndHashCode(callSuper = true)
    public class DailyReport extends TenantEntity {
        private Long userId;
        private LocalDate reportDate;
        private String todayWork;
        private String tomorrowPlan;
        private String issueDesc;
        private String status;
    }
    """
    __tablename__ = "oa_daily_report"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    create_by: Mapped[int] = mapped_column(Integer, nullable=True)
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=True)
    update_by: Mapped[int] = mapped_column(Integer, nullable=True)
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=True)
    deleted: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    remark: Mapped[str] = mapped_column(String(500), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)

    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    report_date: Mapped[date] = mapped_column(Date, nullable=True)
    today_work: Mapped[str] = mapped_column(Text, nullable=True)
    tomorrow_plan: Mapped[str] = mapped_column(Text, nullable=True)
    issue_desc: Mapped[str] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="DRAFT", nullable=True)  # DRAFT, SUBMITTED


class LeaveRequest(Base):
    """
    请假申请模型

    类比 Java:
    @Data
    @EqualsAndHashCode(callSuper = true)
    public class LeaveRequest extends TenantEntity {
        private String leaveNo;
        private Long applicantId;
        private String leaveTypeCode;
        private LocalDateTime startTime;
        private LocalDateTime endTime;
        private BigDecimal totalHours;
        private String reason;
        private String status;
        private Long instanceId;
    }
    """
    __tablename__ = "oa_leave_request"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    create_by: Mapped[int] = mapped_column(Integer, nullable=True)
    create_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=True)
    update_by: Mapped[int] = mapped_column(Integer, nullable=True)
    update_time: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=True)
    deleted: Mapped[int] = mapped_column(Integer, default=0, nullable=True)
    remark: Mapped[str] = mapped_column(String(500), nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(32), nullable=False, index=True)

    leave_no: Mapped[str] = mapped_column(String(50), nullable=True)
    applicant_id: Mapped[int] = mapped_column(Integer, nullable=False)
    leave_type_code: Mapped[str] = mapped_column(String(20), nullable=True)  # ANNUAL, SICK, PERSONAL等
    start_time: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    end_time: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    total_hours: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=True)
    reason: Mapped[str] = mapped_column(String(500), nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="DRAFT", nullable=True)  # DRAFT, APPROVING, APPROVED, REJECTED
    instance_id: Mapped[int] = mapped_column(Integer, nullable=True)  # 工作流实例ID
