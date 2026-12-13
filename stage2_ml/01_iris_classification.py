"""阶段 2 第一个练习：完整的机器学习流程（鸢尾花分类）。

本脚本覆盖阶段 2 的五个核心概念：
1. 训练集 / 测试集划分
2. 模型训练
3. 评估指标（准确率、混淆矩阵、分类报告）
4. 交叉验证
5. 过拟合的直观演示

运行方式：python stage2_ml/01_iris_classification.py
"""

import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 把 sklearn 自带的英文名称翻译成中文
FEATURE_NAMES_CN = ["花萼长度(cm)", "花萼宽度(cm)", "花瓣长度(cm)", "花瓣宽度(cm)"]
TARGET_NAMES_CN = ["山鸢尾", "变色鸢尾", "弗吉尼亚鸢尾"]


def pad(s, width):
    """按终端显示宽度补空格：中文占 2 列，英文占 1 列。"""
    s = str(s)
    used = sum(2 if ord(ch) > 127 else 1 for ch in s)
    return s + " " * max(0, width - used)


def print_cn_report(y_true, y_pred, names):
    """把分类报告的表头也改成中文（sklearn 默认是英文）。"""
    r = classification_report(
        y_true, y_pred, target_names=names, output_dict=True, zero_division=0
    )
    print(pad("类别", 12) + pad("精确率", 10) + pad("召回率", 10) + pad("F1值", 10) + "样本数")
    for name in names:
        d = r[name]
        print(pad(name, 12) + pad(f"{d['precision']:.3f}", 10)
              + pad(f"{d['recall']:.3f}", 10) + pad(f"{d['f1-score']:.3f}", 10)
              + str(int(d["support"])))
    for label, key in [("准确率", "accuracy"), ("宏平均", "macro avg"), ("加权平均", "weighted avg")]:
        if key == "accuracy":
            print(pad(label, 12) + pad("", 10) + pad("", 10) + pad(f"{r[key]:.3f}", 10) + str(len(y_true)))
        else:
            d = r[key]
            print(pad(label, 12) + pad(f"{d['precision']:.3f}", 10)
                  + pad(f"{d['recall']:.3f}", 10) + pad(f"{d['f1-score']:.3f}", 10)
                  + str(int(d["support"])))


def main():
    # ---- 1. 加载数据 ----
    iris = load_iris()
    X, y = iris.data, iris.target
    print("数据形状：", X.shape, "（150 个样本，每个 4 个特征）")
    print("特征名：", FEATURE_NAMES_CN)
    print("类别名：", TARGET_NAMES_CN)

    # ---- 2. 划分训练集与测试集 ----
    # 测试集不参与训练，只用于最后评估，模拟"没见过的新数据"
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    print(f"\n训练集 {len(X_train)} 条，测试集 {len(X_test)} 条")

    # ---- 3. 训练模型 ----
    # 决策树：对数据不做缩放也能工作，先用它跑通流程
    clf = DecisionTreeClassifier(random_state=42)
    clf.fit(X_train, y_train)

    # ---- 4. 评估指标 ----
    y_pred = clf.predict(X_test)
    print(f"\n测试集准确率：{accuracy_score(y_test, y_pred):.3f}")
    print("\n混淆矩阵（行=真实，列=预测，顺序同上）：")
    print(confusion_matrix(y_test, y_pred))
    print("\n分类报告：")
    print_cn_report(y_test, y_pred, TARGET_NAMES_CN)

    # ---- 5. 交叉验证 ----
    # 只做一次训练/划分结果可能不稳定，交叉验证把数据切成多份轮着当测试集
    scores = cross_val_score(DecisionTreeClassifier(random_state=42), X, y, cv=5)
    print(f"\n5 折交叉验证准确率：{scores.round(3)}，均值 {scores.mean():.3f}")

    # ---- 6. 过拟合演示 ----
    # 限制树的最大深度=1（欠拟合）与不限制（可能过拟合）对比训练/测试表现
    print("\n--- 过拟合演示：树的最大深度对训练/测试准确率的影响 ---")
    for depth in [1, 2, 3, None]:
        model = DecisionTreeClassifier(max_depth=depth, random_state=42)
        model.fit(X_train, y_train)
        train_acc = accuracy_score(y_train, model.predict(X_train))
        test_acc = accuracy_score(y_test, model.predict(X_test))
        print(f"最大深度={str(depth):>4}  训练准确率={train_acc:.3f}  测试准确率={test_acc:.3f}")

    # ---- 7. 用管道（Pipeline）规范流程 ----
    # 逻辑回归对特征尺度敏感，先标准化再训练；Pipeline 保证每一步可复用
    pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=200))
    pipe.fit(X_train, y_train)
    print(f"\n逻辑回归（含标准化）测试准确率：{accuracy_score(y_test, pipe.predict(X_test)):.3f}")


if __name__ == "__main__":
    main()
