from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from config.db_config import get_db
from crud import news

#创建APIRouter实例
#prefix:路由前缀
#tags 分组名称
router=APIRouter(prefix="/api/news",tags=["news"])
# 接口实现流程
# 模块化路由 → API 接口规范文档
# 定义模型类 → 数据库表（数据库设计文档）
# 在 crud 文件夹里面创建文件，封装操作数据库的方法
# 在路由处理函数里调用 crud 封装好的方法，响应结果
@router.get("/categories")
async def get_categories(skip:int=0,limit:int=100,db:AsyncSession=Depends(get_db)):
    # 先获取数据库里面新闻分类数据 → 先定义模型类 → 封装查询数据的方法
    categories=await news.get_categories(db,skip,limit)
    return {
        "code":200,
        "message":"获取新闻分类成功",
        "data":categories
    }