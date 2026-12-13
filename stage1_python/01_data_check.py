"""阶段 1 第一个练习：读取 CSV、清洗、分组统计、生成图表。

运行方式：python stage1_python/01_data_check.py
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
OUTPUT = Path(__file__).with_name("sales_by_city.png")


def main():
    df = pd.read_csv(DATA)
    print("原始数据：")
    print(df.to_string(index=False))

    # 1. 清洗：去掉退单，丢掉金额缺失的行
    df = df[df["note"] != "退单"].copy()
    df = df.dropna(subset=["amount"])
    print(f"\n清洗后剩余 {len(df)} 条记录")

    # 2. 分组统计：按城市汇总销售额
    by_city = df.groupby("city")["amount"].sum().sort_values(ascending=False)
    print("\n各城市销售额合计：")
    print(by_city.to_string())

    # 3. 画图并保存
    by_city.plot(kind="bar", color="#4C78A8")
    plt.title("Sales by city")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.savefig(OUTPUT, dpi=120)
    print(f"\n图表已保存：{OUTPUT.name}")


if __name__ == "__main__":
    main()
