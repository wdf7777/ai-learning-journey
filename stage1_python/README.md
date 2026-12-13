# 阶段 1 · 练习 1：数据处理四步走

## 这个练习练什么

一条数据分析的完整链路：**读数据 → 清洗 → 分组统计 → 画图**。
这是阶段 1 的核心验收标准，也是以后每个机器学习项目的起手式。

## 怎么练

1. 打开 `01_practice.py`，里面有 4 个 TODO，每个都带提示。
2. **先自己写**，卡住了再看下面的分级提示，最后实在不行才对照 `01_data_check.py`。
3. 写完后运行脚本，再运行自检脚本看是否通过：

```bash
python stage1_python/01_practice.py      # 跑你写的代码
python stage1_python/check_practice.py   # 自动批改
```

## 四个任务

| 任务 | 要做的事 | 涉及知识点 |
| -- | -- | -- |
| 1 | 读取 `sales.csv` 到变量 `df` | `pd.read_csv()` |
| 2 | 去掉"退单"行，丢掉金额为空的行 | 布尔筛选、`dropna()` |
| 3 | 按城市汇总销售额并从高到低排序 | `groupby()`、`sort_values()` |
| 4 | 画柱状图并保存为 `practice_by_city.png` | `plot()`、`savefig()` |

## 分级提示

**任务 2 卡住了？**
- 一级：`df["note"] != "退单"` 会得到一串 True/False，用它做筛选。
- 二级：`df[df["note"] != "退单"]` 取出行；空值用 `df.dropna(subset=["amount"])`。
- 三级：连起来写 `df = df[df["note"] != "退单"].dropna(subset=["amount"]).copy()`。

**任务 3 卡住了？**
- 一级：`groupby` 就是"按某一列分组，对另一列做计算"。
- 二级：`df.groupby("city")["amount"].sum()` 是各城市销售额。
- 三级：末尾加 `.sort_values(ascending=False)` 变成降序。

**任务 4 卡住了？**
- 照着 `01_data_check.py` 的最后一段改：把标题换成"各城市销售额"，输出文件名换成 `practice_by_city.png`。

## 预期输出（写对了应该看到）

```
清洗后剩余 9 条记录

各城市销售额合计：
city
深圳    4070
上海    1330
北京    1295
广州     560
```

同时目录下会生成 `practice_by_city.png`，中文标题正常显示（不是方块）。

## 验收标准

自检脚本 `check_practice.py` 全部通过，具体检查四件事：

1. 清洗后剩余 **9** 条
2. 四个城市的销售额分别是：深圳 4070、上海 1330、北京 1295、广州 560
3. 分组结果按**金额降序**排列
4. 图表文件已生成且非空

## 常见错误

- **清洗后剩 12 条或 10 条**：筛选条件没生效，检查 note 列的字符串是不是写成了 `"退单"`（中文引号/空格会导致不匹配）。
- **中文显示为方块**：没设置 `plt.rcParams["font.sans-serif"]`，骨架里已经配好了，别删掉。
- **`NotImplementedError`**：对应的 TODO 还没写。
- **图表没生成**：`plt.savefig()` 要写在 `plot()` 之后。
