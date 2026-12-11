"""检验报告抽取流水线。

探针口径：
    - 每条记录是一个 10 元整数数组 ``values``（0–127）；
    - 输出 ``label`` = 数组元素之和对 8 取模（类别标签 0–7）。

实现要点：
    - 无状态、纯函数：``process`` 不依赖历史调用，`reset`` 清空即可复现；
    - 不做中间缓存、不复制输入，峰值内存与批大小线性相关且只有输出本身；
    - 单遍列表推导 + C 层 ``sum``，避免逐项 Python 循环开销。
"""

LABELS = 8
_MASK = LABELS - 1


def prepare(items):
    """预检批次；当前实现无状态，仅做轻量校验后返回。"""
    if items is None:
        raise TypeError("items must be a sequence, not None")
    return None


def process(batch, options=None):
    """对一批记录做抽取判定，返回与输入等长的结果列表。"""
    if not batch:
        return []
    return [{"label": sum(item["values"]) & _MASK} for item in batch]


def reset():
    """清空任何模块级状态（本实现无状态，保留接口语义）。"""
    return None
