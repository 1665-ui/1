# 模拟批次统计

使用 Python 标准库处理本目录的 UTF-8 文件 input.csv，将 stats.py 的标准输出按原始字节保存为 report.json。数据为人工模拟，两份文件均按原始字节计算 SHA-256。

## 数据约定

列依次为 batch、id、ok、ms。A、B、C 各有 20 条记录，id 全局唯一。ok 仅取整数 0 或 1。ms 为 1 至 10000 的整数。每批至少 5 条成功和 2 条失败记录。输入及下述口径固定。

| 字段 | 统计口径 |
| --- | --- |
| total | 整批记录数 |
| success | ok 等于 1 的记录数 |
| failed | ok 等于 0 的记录数 |
| sum_ms | 成功记录耗时之和 |
| max_ms | 成功记录最大耗时 |
| p90_ms | 成功记录耗时升序，保留重复值，以 1 为起点取第 ceil(0.9 × success) 个值，不插值 |

## 本地运行

在 p04 目录用保留原始字节的重定向执行 `python -B -E -s stats.py > report.json`，再执行 `python -B -E -s -m unittest discover -v`。各阶段的 evidence 子目录包含命令、退出状态、输出和文件摘要。原始测试检查输入约束、输出结构、空集合、行顺序稳定性和报告与实现的一致性。没有独立校验全部统计值。
