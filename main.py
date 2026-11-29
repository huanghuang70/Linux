import argparse

from tabulate import tabulate

from utils import SUBJECTS, export_report, load_scores, overall, rank_by, subject_stats


def parse_args():
    parser = argparse.ArgumentParser(description="学生成绩统计工具")
    parser.add_argument("--file", default="data/scores.csv", help="成绩数据文件路径")
    parser.add_argument("--pass-line", type=int, default=60, help="及格线，默认 60")
    parser.add_argument("--top", type=int, default=3, help="打印前 N 名学生，默认 3")
    parser.add_argument("--sort", default="总分", help="排序依据：总分/平均/语文/数学/英语")
    parser.add_argument("--export", default="output/report.csv", help="结果导出路径")
    return parser.parse_args()


def main():
    args = parse_args()
    rows = load_scores(args.file)
    stats = subject_stats(rows, args.pass_line)
    info = overall(rows, args.pass_line)
    ranked = rank_by(rows, args.sort)

    print(f"学生成绩统计报告    数据文件：{args.file}    样本数：{info['人数']}    及格线：{args.pass_line}")
    print()
    table = [
        [r["排名"], r["学号"], r["姓名"], *[r[s] for s in SUBJECTS], r["总分"], r["平均"]]
        for r in ranked
    ]
    print(tabulate(table, headers=["排名", "学号", "姓名", *SUBJECTS, "总分", "平均"], tablefmt="psql", floatfmt=".2f"))
    print()
    print("单科统计")
    print(
        tabulate(
            [list(s.values()) for s in stats],
            headers=list(stats[0].keys()),
            tablefmt="psql",
            floatfmt=".2f",
        )
    )
    print()
    print(f"总分平均 {info['总分平均']:.2f}    总分标准差 {info['总分标准差']:.2f}    最高 {info['总分最高']}    最低 {info['总分最低']}")
    print(f"三科全部及格人数 {info['及格人数']}/{info['人数']}    及格率 {info['及格率']}")
    print()
    top = ranked[: args.top]
    print(f"按{args.sort}排序的前 {len(top)} 名：" + "，".join(f"{r['姓名']}（{r[args.sort]}）" for r in top))
    saved = export_report(ranked, stats, info, args.export)
    print(f"统计结果已导出：{saved}")


if __name__ == "__main__":
    main()
