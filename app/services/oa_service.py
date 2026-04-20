"""
OA业务服务
类比 Java: OaService.java

Java原版:
@Service
public class OaService {
    public List<DailyReport> listReports() { ... }
    public List<LeaveRequest> listLeaves() { ... }
}
"""
from datetime import datetime, date
from decimal import Decimal
from sqlalchemy.orm import Session

from app.models.oa import DailyReport, LeaveRequest


class OaService:
    """OA业务服务"""

    def list_reports(self, db: Session, tenant_id: str) -> list:
        """
        获取日报列表

        类比 Java:
        public List<DailyReport> listReports() { ... }
        """
        # 查询数据库
        reports = db.query(DailyReport).filter(
            DailyReport.tenant_id == tenant_id,
            DailyReport.deleted == 0
        ).order_by(DailyReport.report_date.desc()).all()

        return reports

    def create_report(self, db: Session, tenant_id: str, user_id: int, body: dict) -> DailyReport:
        """创建日报"""
        report = DailyReport(
            tenant_id=tenant_id,
            user_id=user_id,
            report_date=body.get("reportDate", date.today()),
            today_work=body.get("todayWork", ""),
            tomorrow_plan=body.get("tomorrowPlan", ""),
            issue_desc=body.get("issueDesc", ""),
            status=body.get("status", "DRAFT"),
            deleted=0,
            create_by=user_id,
            update_by=user_id,
            create_time=datetime.now(),
            update_time=datetime.now()
        )
        db.add(report)
        db.commit()
        db.refresh(report)
        return report

    def list_leaves(self, db: Session, tenant_id: str) -> list:
        """
        获取请假列表

        类比 Java:
        public List<LeaveRequest> listLeaves() { ... }
        """
        leaves = db.query(LeaveRequest).filter(
            LeaveRequest.tenant_id == tenant_id,
            LeaveRequest.deleted == 0
        ).order_by(LeaveRequest.create_time.desc()).all()

        return leaves

    def create_leave(self, db: Session, tenant_id: str, user_id: int, body: dict) -> LeaveRequest:
        """创建请假申请"""
        # 生成请假编号
        leave_no = f"LV{datetime.now().strftime('%Y%m%d')}{user_id:04d}"

        leave = LeaveRequest(
            tenant_id=tenant_id,
            leave_no=leave_no,
            applicant_id=user_id,
            leave_type_code=body.get("leaveTypeCode", "ANNUAL"),
            start_time=body.get("startTime"),
            end_time=body.get("endTime"),
            total_hours=Decimal(str(body.get("totalHours", 8))),
            reason=body.get("reason", ""),
            status="DRAFT",
            deleted=0,
            create_by=user_id,
            update_by=user_id,
            create_time=datetime.now(),
            update_time=datetime.now()
        )
        db.add(leave)
        db.commit()
        db.refresh(leave)
        return leave


oa_service = OaService()
