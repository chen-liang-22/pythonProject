-- OA系统数据库初始化脚本
-- 类比 Java项目的数据库表结构

-- 租户表
CREATE TABLE IF NOT EXISTS `oa_tenant` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL COMMENT '租户ID',
    `tenant_code` VARCHAR(50) DEFAULT NULL COMMENT '租户编码',
    `tenant_name` VARCHAR(100) DEFAULT NULL COMMENT '租户名称',
    `status` VARCHAR(20) DEFAULT 'ENABLE' COMMENT '状态',
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_tenant_id` (`tenant_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='租户表';

-- 用户表
CREATE TABLE IF NOT EXISTS `oa_user` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL COMMENT '租户ID',
    `username` VARCHAR(50) NOT NULL COMMENT '用户名',
    `password` VARCHAR(255) NOT NULL COMMENT '密码',
    `nick_name` VARCHAR(50) DEFAULT NULL COMMENT '昵称',
    `dept_id` BIGINT DEFAULT NULL COMMENT '部门ID',
    `mobile` VARCHAR(20) DEFAULT NULL COMMENT '手机号',
    `email` VARCHAR(100) DEFAULT NULL COMMENT '邮箱',
    `status` VARCHAR(10) DEFAULT '0' COMMENT '状态 0正常 1停用',
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_tenant_id` (`tenant_id`),
    KEY `idx_username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 角色表
CREATE TABLE IF NOT EXISTS `oa_role` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL,
    `role_name` VARCHAR(50) DEFAULT NULL COMMENT '角色名称',
    `role_key` VARCHAR(50) DEFAULT NULL COMMENT '角色标识',
    `data_scope` VARCHAR(20) DEFAULT NULL COMMENT '数据权限',
    `status` VARCHAR(10) DEFAULT '0',
    `sort_num` INT DEFAULT 0,
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_tenant_id` (`tenant_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='角色表';

-- 菜单表
CREATE TABLE IF NOT EXISTS `oa_menu` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL,
    `parent_id` BIGINT DEFAULT 0 COMMENT '父菜单ID',
    `menu_name` VARCHAR(50) DEFAULT NULL COMMENT '菜单名称',
    `menu_type` VARCHAR(10) DEFAULT NULL COMMENT '类型 M目录 C菜单 F按钮',
    `route_name` VARCHAR(100) DEFAULT NULL COMMENT '路由名称',
    `path` VARCHAR(200) DEFAULT NULL COMMENT '路由路径',
    `component` VARCHAR(200) DEFAULT NULL COMMENT '组件路径',
    `perms` VARCHAR(100) DEFAULT NULL COMMENT '权限标识',
    `icon` VARCHAR(100) DEFAULT NULL COMMENT '图标',
    `visible` VARCHAR(10) DEFAULT '0' COMMENT '是否显示',
    `status` VARCHAR(10) DEFAULT '0',
    `sort_num` INT DEFAULT 0,
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_tenant_id` (`tenant_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='菜单表';

-- 部门表
CREATE TABLE IF NOT EXISTS `oa_dept` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL,
    `parent_id` BIGINT DEFAULT 0,
    `ancestors` VARCHAR(200) DEFAULT NULL COMMENT '祖级列表',
    `dept_name` VARCHAR(50) DEFAULT NULL COMMENT '部门名称',
    `leader_user_id` BIGINT DEFAULT NULL COMMENT '负责人ID',
    `phone` VARCHAR(20) DEFAULT NULL,
    `email` VARCHAR(100) DEFAULT NULL,
    `status` VARCHAR(10) DEFAULT '0',
    `sort_num` INT DEFAULT 0,
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_tenant_id` (`tenant_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='部门表';

-- 用户角色关联表
CREATE TABLE IF NOT EXISTS `oa_user_role` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `user_id` BIGINT NOT NULL,
    `role_id` BIGINT NOT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_user_id` (`user_id`),
    KEY `idx_role_id` (`role_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户角色关联表';

-- 角色菜单关联表
CREATE TABLE IF NOT EXISTS `oa_role_menu` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `role_id` BIGINT NOT NULL,
    `menu_id` BIGINT NOT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_role_id` (`role_id`),
    KEY `idx_menu_id` (`menu_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='角色菜单关联表';

-- 日报表
CREATE TABLE IF NOT EXISTS `oa_daily_report` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL,
    `user_id` BIGINT NOT NULL COMMENT '用户ID',
    `report_date` DATE DEFAULT NULL COMMENT '日报日期',
    `today_work` TEXT COMMENT '今日工作',
    `tomorrow_plan` TEXT COMMENT '明日计划',
    `issue_desc` TEXT COMMENT '问题说明',
    `status` VARCHAR(20) DEFAULT 'DRAFT' COMMENT '状态 DRAFT SUBMITTED',
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_tenant_id` (`tenant_id`),
    KEY `idx_user_id` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='日报表';

-- 请假申请表
CREATE TABLE IF NOT EXISTS `oa_leave_request` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL,
    `leave_no` VARCHAR(50) DEFAULT NULL COMMENT '请假编号',
    `applicant_id` BIGINT NOT NULL COMMENT '申请人ID',
    `leave_type_code` VARCHAR(20) DEFAULT NULL COMMENT '请假类型 ANNUAL SICK PERSONAL',
    `start_time` DATETIME DEFAULT NULL COMMENT '开始时间',
    `end_time` DATETIME DEFAULT NULL COMMENT '结束时间',
    `total_hours` DECIMAL(10,2) DEFAULT NULL COMMENT '总时长(小时)',
    `reason` VARCHAR(500) DEFAULT NULL COMMENT '请假原因',
    `status` VARCHAR(20) DEFAULT 'DRAFT' COMMENT '状态 DRAFT APPROVING APPROVED REJECTED',
    `instance_id` BIGINT DEFAULT NULL COMMENT '工作流实例ID',
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_tenant_id` (`tenant_id`),
    KEY `idx_applicant_id` (`applicant_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='请假申请表';

-- 工作流定义表
CREATE TABLE IF NOT EXISTS `oa_workflow_definition` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL,
    `definition_code` VARCHAR(50) DEFAULT NULL COMMENT '流程编码',
    `definition_name` VARCHAR(100) DEFAULT NULL COMMENT '流程名称',
    `biz_type` VARCHAR(20) DEFAULT NULL COMMENT '业务类型 LEAVE EXPENSE',
    `version` INT DEFAULT 1,
    `status` VARCHAR(20) DEFAULT 'ENABLE',
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_tenant_id` (`tenant_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='工作流定义表';

-- 工作流实例表
CREATE TABLE IF NOT EXISTS `oa_workflow_instance` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL,
    `definition_id` BIGINT NOT NULL COMMENT '流程定义ID',
    `biz_id` BIGINT DEFAULT NULL COMMENT '业务ID',
    `biz_type` VARCHAR(20) DEFAULT NULL COMMENT '业务类型',
    `applicant_id` BIGINT DEFAULT NULL COMMENT '申请人ID',
    `status` VARCHAR(20) DEFAULT 'RUNNING' COMMENT '状态 RUNNING FINISHED CANCELED',
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_tenant_id` (`tenant_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='工作流实例表';

-- 工作流任务表
CREATE TABLE IF NOT EXISTS `oa_workflow_task` (
    `id` BIGINT NOT NULL AUTO_INCREMENT,
    `tenant_id` VARCHAR(32) NOT NULL,
    `instance_id` BIGINT NOT NULL COMMENT '实例ID',
    `task_name` VARCHAR(100) DEFAULT NULL COMMENT '任务名称',
    `assignee_id` BIGINT DEFAULT NULL COMMENT '处理人ID',
    `action_status` VARCHAR(20) DEFAULT 'PENDING' COMMENT '状态 PENDING APPROVED REJECTED',
    `node_key` VARCHAR(50) DEFAULT NULL COMMENT '节点标识',
    `action_time` DATETIME DEFAULT NULL COMMENT '处理时间',
    `comment` VARCHAR(500) DEFAULT NULL COMMENT '审批意见',
    `create_by` BIGINT DEFAULT NULL,
    `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
    `update_by` BIGINT DEFAULT NULL,
    `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `deleted` INT DEFAULT 0,
    `remark` VARCHAR(500) DEFAULT NULL,
    PRIMARY KEY (`id`),
    KEY `idx_tenant_id` (`tenant_id`),
    KEY `idx_instance_id` (`instance_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='工作流任务表';

-- 初始化默认租户
INSERT INTO `oa_tenant` (`tenant_id`, `tenant_code`, `tenant_name`, `status`) VALUES
('000001', 'DEFAULT', '默认租户', 'ENABLE');

-- 初始化管理员账号 (密码: 123456, BCrypt加密)
INSERT INTO `oa_user` (`tenant_id`, `username`, `password`, `nick_name`, `status`) VALUES
('000001', 'admin', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/X4.qO.1BpN3GJKBGq', '管理员', '0');

-- 初始化角色
INSERT INTO `oa_role` (`tenant_id`, `role_name`, `role_key`, `data_scope`, `status`) VALUES
('000001', '超级管理员', 'super-admin', 'ALL', '0'),
('000001', '管理员', 'admin', 'DEPT_AND_CHILD', '0');

-- 初始化工作流定义
INSERT INTO `oa_workflow_definition` (`tenant_id`, `definition_code`, `definition_name`, `biz_type`, `status`) VALUES
('000001', 'LEAVE_FLOW', '请假审批流程', 'LEAVE', 'ENABLE');
