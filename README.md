# 学生成绩统计工具

一个用于演示 Git 与 GitHub 项目托管流程的 Python 小项目：读取 CSV 成绩表，统计总分、平均分、单科指标、及格率和标准差，输出排名表并导出结果。

## 功能

- 读取 `data/scores.csv` 中的学号、姓名与各科成绩
- 计算每名学生总分与平均分，并按指定字段排名
- 统计语文、数学、英语的平均分、最高分、最低分、及格率与标准差
- 统计三科全及格人数与班级整体及格率
- 将排名与统计结果导出为 `output/report.csv`

## 环境要求

- Python 3.8 及以上
- Git（用于版本管理）
- 第三方依赖：`tabulate`（版本见 `requirements.txt`）

## 安装依赖

```bash
pip3 install -r requirements.txt
```

## 运行方式

在项目根目录执行：

```bash
python3 main.py
```

Windows 环境使用：

```bash
python main.py
```

## 参数说明

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `--file` | `data/scores.csv` | 成绩数据文件路径 |
| `--pass-line` | `60` | 及格线 |
| `--top` | `3` | 打印前 N 名学生 |
| `--sort` | `总分` | 排序依据：总分、平均、语文、数学、英语 |
| `--export` | `output/report.csv` | 统计结果导出路径 |

## 示例

```bash
python3 main.py --file data/scores.csv --pass-line 60 --top 3
python3 main.py --sort 数学 --top 5
```

## 目录结构

```
python-score-tool/
├── main.py            # 主程序入口，负责参数解析与结果输出
├── utils.py           # 数据读取、统计、排名与导出
├── data/
│   └── scores.csv     # 示例成绩数据
├── requirements.txt   # 依赖清单
├── .gitignore         # Git 忽略规则
└── README.md          # 项目说明
```

## 说明

`.gitignore` 已排除 Python 缓存目录、虚拟环境、编辑器配置以及 `output/` 下的运行产物，避免无关文件和本地临时文件被提交到远程仓库。
