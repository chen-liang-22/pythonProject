"""
统一响应模型
类比 Java: ApiResponse<T>

Java原版:
@Data
@NoArgsConstructor
@AllArgsConstructor
public class ApiResponse<T> {
    private int code;
    private String msg;
    private T data;
}
"""
from typing import Generic, TypeVar, Optional
from pydantic import BaseModel

T = TypeVar('T')


class ApiResponse(BaseModel, Generic[T]):
    """
    统一API响应模型

    类比 Java:
    @Data
    public class ApiResponse<T> {
        private int code;
        private String msg;
        private T data;
    }
    """
    code: int = 200
    msg: str = "success"
    data: Optional[T] = None

    @classmethod
    def ok(cls, data: T = None, msg: str = "success") -> "ApiResponse[T]":
        """
        成功响应
        类比 Java: ApiResponse.ok(data)
        """
        return cls(code=200, msg=msg, data=data)

    @classmethod
    def fail(cls, msg: str, code: int = 500) -> "ApiResponse[T]":
        """
        失败响应
        类比 Java: ApiResponse.fail(msg)
        """
        return cls(code=code, msg=msg, data=None)


class PageResult(BaseModel, Generic[T]):
    """
    分页结果模型

    类比 Java:
    @Data
    public class PageResult<T> {
        private List<T> rows;
        private long total;
        private int pageNum;
        private int pageSize;
    }
    """
    rows: list[T]
    total: int
    page_num: int
    page_size: int

    @classmethod
    def of(cls, rows: list[T], total: int, page_num: int, page_size: int) -> "PageResult[T]":
        """创建分页结果"""
        return cls(rows=rows, total=total, page_num=page_num, page_size=page_size)

    @classmethod
    def empty(cls, page_num: int = 1, page_size: int = 10) -> "PageResult[T]":
        """空分页结果"""
        return cls(rows=[], total=0, page_num=page_num, page_size=page_size)


class PageQuery(BaseModel):
    """
    分页查询参数

    类比 Java:
    @Data
    public class PageQuery {
        private int pageNum = 1;
        private int pageSize = 10;
        private String keyword;
    }
    """
    page_num: int = 1
    page_size: int = 10
    keyword: Optional[str] = None
