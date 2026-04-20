"""
菜单服务
类比 Java: MenuService.java

Java原版:
@Service
public class MenuService {
    public List<Menu> listMenusAsTree() { ... }
    public Menu getMenuDetail(Long menuId) { ... }
    public Menu createMenu(Map<String, Object> body) { ... }
    ...
}
"""
from datetime import datetime
from typing import Optional, List
from sqlalchemy.orm import Session
from collections import defaultdict

from app.core.exceptions import BusinessException
from app.core.tenant import TenantContext
from app.models.user import Menu


class MenuService:
    """菜单服务"""

    def list_menus(self, db: Session, tenant_id: str) -> List[Menu]:
        """
        获取菜单列表

        类比 Java:
        public List<Menu> listMenus() { ... }
        """
        menus = db.query(Menu).filter(
            Menu.tenant_id == tenant_id,
            Menu.deleted == 0
        ).order_by(Menu.sort_num.asc(), Menu.create_time.desc()).all()

        return menus

    def list_menus_as_tree(self, db: Session, tenant_id: str) -> List[dict]:
        """
        获取菜单树形结构

        类比 Java:
        public List<Menu> listMenusAsTree() {
            List<Menu> menus = listMenus();
            Map<Long, List<Menu>> groupByParent = menus.stream()
                .collect(Collectors.groupingBy(Menu::getParentId));
            menus.forEach(menu -> menu.setChildren(groupByParent.getOrDefault(menu.getId(), new ArrayList<>())));
            return groupByParent.getOrDefault(0L, new ArrayList<>());
        }
        """
        menus = self.list_menus(db, tenant_id)

        # 按父ID分组
        group_by_parent = defaultdict(list)
        for menu in menus:
            group_by_parent[menu.parent_id].append(menu)

        # 设置children
        for menu in menus:
            menu_dict = self._menu_to_dict(menu)
            menu_dict["children"] = [
                self._menu_to_dict(child) for child in group_by_parent.get(menu.id, [])
            ]

        # 返回顶级菜单
        return [self._menu_to_dict(menu) for menu in group_by_parent.get(0, [])]

    def _menu_to_dict(self, menu: Menu) -> dict:
        """菜单对象转字典"""
        return {
            "id": menu.id,
            "parentId": menu.parent_id,
            "menuName": menu.menu_name,
            "menuType": menu.menu_type,
            "routeName": menu.route_name,
            "path": menu.path,
            "component": menu.component,
            "perms": menu.perms,
            "icon": menu.icon,
            "visible": menu.visible,
            "status": menu.status,
            "sortNum": menu.sort_num,
            "createTime": menu.create_time.isoformat() if menu.create_time else None
        }

    def get_menu_detail(self, db: Session, tenant_id: str, menu_id: int) -> Menu:
        """
        获取菜单详情

        类比 Java:
        public Menu getMenuDetail(Long menuId) { ... }
        """
        menu = self._find_menu(db, tenant_id, menu_id)
        if not menu:
            raise BusinessException("菜单不存在")
        return menu

    def _find_menu(self, db: Session, tenant_id: str, menu_id: int) -> Optional[Menu]:
        """查找菜单"""
        return db.query(Menu).filter(
            Menu.tenant_id == tenant_id,
            Menu.id == menu_id,
            Menu.deleted == 0
        ).first()

    def create_menu(self, db: Session, tenant_id: str, body: dict) -> Menu:
        """
        创建菜单

        类比 Java:
        public Menu createMenu(Map<String, Object> body) { ... }
        """
        menu_name = self._trim_value(body.get("menuName"))
        menu_type = self._trim_value(body.get("menuType"))

        if not menu_name or not menu_type:
            raise BusinessException("菜单名称和菜单类型不能为空")

        menu = Menu(
            tenant_id=tenant_id,
            parent_id=self._default_parent_id(body.get("parentId")),
            menu_name=menu_name,
            menu_type=menu_type,
            route_name=self._trim_value(body.get("routeName")),
            path=self._trim_value(body.get("path")),
            component=self._trim_value(body.get("component")),
            perms=self._trim_value(body.get("perms")),
            icon=self._trim_value(body.get("icon")),
            visible=self._default_visible(body.get("visible")),
            status=self._default_status(body.get("status")),
            sort_num=self._default_sort_num(body.get("sortNum")),
            deleted=0,
            create_by=1,
            update_by=1,
            create_time=datetime.now(),
            update_time=datetime.now()
        )

        db.add(menu)
        db.commit()
        db.refresh(menu)

        return menu

    def update_menu(self, db: Session, tenant_id: str, menu_id: int, body: dict) -> Menu:
        """
        更新菜单

        类比 Java:
        public Menu updateMenu(Long menuId, Map<String, Object> body) { ... }
        """
        menu = self._find_menu(db, tenant_id, menu_id)
        if not menu:
            raise BusinessException("菜单不存在")

        menu_name = self._trim_value(body.get("menuName"))
        if not menu_name:
            raise BusinessException("菜单名称不能为空")

        menu.parent_id = self._default_parent_id(body.get("parentId"))
        menu.menu_name = menu_name
        menu.menu_type = self._trim_value(body.get("menuType"))
        menu.route_name = self._trim_value(body.get("routeName"))
        menu.path = self._trim_value(body.get("path"))
        menu.component = self._trim_value(body.get("component"))
        menu.perms = self._trim_value(body.get("perms"))
        menu.icon = self._trim_value(body.get("icon"))
        menu.visible = self._default_visible(body.get("visible"))
        menu.status = self._default_status(body.get("status"))
        menu.sort_num = self._default_sort_num(body.get("sortNum"))
        menu.update_by = 1
        menu.update_time = datetime.now()

        db.commit()
        db.refresh(menu)

        return menu

    def delete_menu(self, db: Session, tenant_id: str, menu_id: int) -> None:
        """
        删除菜单

        类比 Java:
        public void deleteMenu(Long menuId) { ... }
        """
        menu = self._find_menu(db, tenant_id, menu_id)
        if not menu:
            raise BusinessException("菜单不存在")

        menu.deleted = 1
        menu.update_by = 1
        menu.update_time = datetime.now()

        db.commit()

    def _trim_value(self, value) -> str:
        """去除空白"""
        if value is None:
            return ""
        return str(value).strip()

    def _default_status(self, value) -> str:
        """默认状态"""
        v = self._trim_value(value)
        return v if v else "0"

    def _default_visible(self, value) -> str:
        """默认可见性"""
        v = self._trim_value(value)
        return v if v else "0"

    def _default_sort_num(self, value) -> int:
        """默认排序"""
        if value is None:
            return 0
        try:
            return int(value)
        except:
            return 0

    def _default_parent_id(self, value) -> int:
        """默认父ID"""
        if value is None:
            return 0
        try:
            return int(value)
        except:
            return 0


menu_service = MenuService()
