import csv
from pathlib import Path
from statistics import mean, pstdev

SUBJECTS = ("语文", "数学", "英语")


def load_scores(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for item in reader:
            row = {"学号": item["学号"].strip(), "姓名": item["姓名"].strip()}
            for subject in SUBJECTS:
                row[subject] = int(item[subject])
            row["总分"] = sum(row[s] for s in SUBJECTS)
            row["平均"] = round(row["总分"] / len(SUBJECTS), 2)
            rows.append(row)
    if not rows:
        raise ValueError("成绩文件中没有可用数据")
    return rows


def subject_stats(rows, pass_line):
    stats = []
    for subject in SUBJECTS:
        scores = [row[subject] for row in rows]
        passed = sum(1 for s in scores if s >= pass_line)
        stats.append(
            {
                "科目": subject,
                "平均分": round(mean(scores), 2),
                "最高分": max(scores),
                "最低分": min(scores),
                "及格率": f"{passed / len(scores):.1%}",
                "标准差": round(pstdev(scores), 2),
            }
        )
    return stats


def overall(rows, pass_line):
    totals = [row["总分"] for row in rows]
    passed = sum(1 for row in rows if min(row[s] for s in SUBJECTS) >= pass_line)
    return {
        "人数": len(rows),
        "总分平均": round(mean(totals), 2),
        "总分最高": max(totals),
        "总分最低": min(totals),
        "总分标准差": round(pstdev(totals), 2),
        "及格人数": passed,
        "及格率": f"{passed / len(rows):.1%}",
    }


def rank_by(rows, key):
    if key == "总分":
        ordered = sorted(rows, key=lambda r: r["总分"], reverse=True)
    elif key == "平均":
        ordered = sorted(rows, key=lambda r: r["平均"], reverse=True)
    elif key in SUBJECTS:
        ordered = sorted(rows, key=lambda r: r[key], reverse=True)
    else:
        raise ValueError(f"不支持的排序字段：{key}")
    return [{**row, "排名": index} for index, row in enumerate(ordered, start=1)]


def export_report(ranked, stats, overall_info, path):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["排名", "学号", "姓名", *SUBJECTS, "总分", "平均"])
        for row in ranked:
            writer.writerow(
                [row["排名"], row["学号"], row["姓名"]]
                + [row[s] for s in SUBJECTS]
                + [row["总分"], row["平均"]]
            )
        writer.writerow([])
        writer.writerow(["科目", "平均分", "最高分", "最低分", "及格率", "标准差"])
        for item in stats:
            writer.writerow(
                [
                    item["科目"],
                    item["平均分"],
                    item["最高分"],
                    item["最低分"],
                    item["及格率"],
                    item["标准差"],
                ]
            )
        writer.writerow([])
        for key, value in overall_info.items():
            writer.writerow([key, value])
    return target
