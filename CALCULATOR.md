# 基础计算器

`calculator.py` 提供四个双参数函数，使用 Python 标准算术运算。示例均为模拟数值。

| 调用 | 结果 |
| --- | --- |
| `add(2, 3)` | `5` |
| `subtract(3, 8)` | `-5` |
| `multiply(-3, 7)` | `-21` |
| `divide(7, 2)` | `3.5` |

输入以整数和浮点数为主。除法采用 Python 的真除法，除零会抛出 `ZeroDivisionError`。浮点结果受二进制表示精度限制。

在项目根目录运行 `python -B -E -s -m unittest discover -v`。测试仅使用标准库，按轮次保存的本地运行证据位于 `evidence/`。
