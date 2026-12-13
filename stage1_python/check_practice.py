"""练习 1 自检脚本：运行 python stage1_python/check_practice.py

自动执行你写的 01_practice.py，检查四件事：
  1. 清洗后剩余 9 条
  2. 四个城市销售额正确（深圳 4070、上海 1330、北京 1295、广州 560）
  3. 分组结果按金额降序
  4. practice_by_city.png 已生成且非空

也可指定其他脚本：python check_practice.py 路径/到/你的脚本.py
"""

import contextlib
import io
import re
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).parent
TARGET = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "01_practice.py"
PNG = HERE / "practice_by_city.png"

EXPECTED = {"深圳": 4070, "上海": 1330, "北京": 1295, "广州": 560}


def report(name, ok, detail=""):
    mark = "[通过]" if ok else "[未通过]"
    print(f"{mark} {name}" + (f" — {detail}" if detail else ""))
    return ok


def main():
    if not TARGET.exists():
        print(f"找不到脚本：{TARGET}")
        return

    # 先删掉上次生成的图表，避免上一轮的残留造成误判
    if PNG.exists():
        PNG.unlink()

    buf = io.StringIO()
    error = None
    try:
        with contextlib.redirect_stdout(buf):
            runpy.run_path(str(TARGET), run_name="__main__")
    except NotImplementedError as exc:
        error = str(exc)
    except Exception as exc:  # noqa: BLE001 - 学生代码可能抛任何异常
        error = f"{type(exc).__name__}: {exc}"

    if error:
        print("脚本没跑完：" + error)
        if "TODO" in error:
            print("先把对应的 TODO 写完，再运行自检。")
        return

    output = buf.getvalue()
    print("=== 你的脚本输出 ===")
    print(output.rstrip())
    print("=== 检查结果 ===")

    results = []

    # 检查 1：清洗后条数
    m = re.search(r"清洗后剩余\s*(\d+)\s*条", output)
    count = int(m.group(1)) if m else None
    results.append(report("清洗后剩余 9 条", count == 9, f"实际 {count} 条"))

    # 检查 2 & 3：城市销售额与排序
    section = output.split("各城市销售额合计")[-1]
    # 金额列含缺失值，pandas 会读成浮点，输出可能是 4070.0，需兼容小数
    pairs = re.findall(r"^\s*([\u4e00-\u9fa5]+)\s+(\d+(?:\.\d+)?)\s*$", section, re.MULTILINE)
    actual = {city: int(float(amount)) for city, amount in pairs}
    order = [int(float(amount)) for _, amount in pairs]

    matches = all(actual.get(city) == amount for city, amount in EXPECTED.items())
    extra = set(actual) - set(EXPECTED)
    results.append(
        report(
            "四个城市销售额正确",
            matches and not extra and len(actual) == len(EXPECTED),
            f"实际 {actual}",
        )
    )
    # 空列表不能算"降序通过"，否则解析失败时会误报
    results.append(
        report(
            "按金额降序排列",
            len(order) == len(EXPECTED) and order == sorted(order, reverse=True),
            f"实际顺序 {order}",
        )
    )

    # 检查 4：图表文件
    png_ok = PNG.exists() and PNG.stat().st_size > 1000
    size = PNG.stat().st_size if PNG.exists() else 0
    results.append(report("图表已生成且非空", png_ok, f"大小 {size} 字节"))

    passed = sum(results)
    print(f"\n通过 {passed}/{len(results)} 项" + ("，练习 1 完成！" if passed == len(results) else "，继续改一改。"))


if __name__ == "__main__":
    main()
