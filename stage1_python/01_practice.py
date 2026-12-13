"""练习 1（你来写）：读取 CSV → 清洗 → 分组统计 → 生成图表。

要求：自己补全下面 4 个 TODO，不要看 01_data_check.py 的答案。
写完后运行：python stage1_python/01_practice.py
再运行自检：python stage1_python/check_practice.py

数据 sales.csv 共 12 行，字段含义：
  date=日期  city=城市  category=品类  amount=金额  note=备注（"退单"表示这笔交易取消）
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # 无图形界面也能保存图片
import matplotlib.pyplot as plt
import pandas as pd

# 让图表能正常显示中文（Windows 自带的微软雅黑）
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

DATA = Path(__file__).with_name("sales.csv")
OUTPUT = Path(__file__).with_name("practice_by_city.png")


def main():
    # ── TODO 1：读数据 ────────────────────────────────────────
    # 提示：用 pd.read_csv(DATA) 读取，结果存到变量 df
    # df = ...
    raise NotImplementedError("TODO 1 还没写：读取数据")

    print("原始数据：")
    print(df.to_string(index=False))

    # ── TODO 2：清洗 ──────────────────────────────────────────
    # 目标：
    #   a. 去掉 note 列等于 "退单" 的行
    #   b. 丢掉 amount 列为空（NaN）的行
    # 提示：
    #   按条件筛选行：df[df["note"] != "退单"]
    #   丢掉空值：df.dropna(subset=["amount"])
    #   两步可以连着写，记得最后 .copy()
    # df = ...
    raise NotImplementedError("TODO 2 还没写：清洗数据")

    print(f"\n清洗后剩余 {len(df)} 条记录")

    # ── TODO 3：分组统计 ──────────────────────────────────────
    # 目标：按城市汇总销售额，从高到低排序，存到变量 by_city
    # 提示：df.groupby("city")["amount"].sum().sort_values(ascending=False)
    # by_city = ...
    raise NotImplementedError("TODO 3 还没写：分组统计")

    print("\n各城市销售额合计：")
    print(by_city.to_string())

    # ── TODO 4：画图并保存 ────────────────────────────────────
    # 目标：把 by_city 画成柱状图，保存到 OUTPUT
    # 提示：
    #   by_city.plot(kind="bar", color="#4C78A8")
    #   plt.title("各城市销售额")
    #   plt.tight_layout()
    #   plt.savefig(OUTPUT, dpi=120)
    raise NotImplementedError("TODO 4 还没写：画图并保存")

    print(f"\n图表已保存：{OUTPUT.name}")


if __name__ == "__main__":
    main()
