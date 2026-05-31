# 📚 管理学研究工具箱 | IS Research Toolkit

基于 MISQ、ISR、JMIS、JAIS 四大顶刊近10年(2015-2025) **3070篇**论文数据构建的研究工具集。

> 纯 HTML/CSS/JS 实现，零依赖，双击即用。

---

## 🛠️ 工具列表

| 工具 | 说明 | 文件 |
|------|------|------|
| 📊 理论图谱 | 22个理论×43个变量关系网络，点击变量显示中介/调节 | `管理学理论图谱.html` |
| 🗺️ 选题地图 | 3070篇论文全景分析，哪些领域卷、哪些没人做 | `选题地图.html` |
| 🌌 变量宇宙 | 27个核心变量的定义、量表、前因、后果、中介、调节、经典文献 | `variable_universe.html` |
| 📐 模型绘图器 | 拖拽绘制SEM路径图，支持对齐、导出PNG/SVG | `model_diagrammer.html` |
| 📋 决策记录器 | 记录选题、投稿、方法等决策理由，半年后回看 | `decision_recorder.html` |
| 🏢 选题仓库 | 灵感、问题、变量、理论统一管理，永远不缺选题 | `topic_repo.html` |

---

## 🚀 使用方法

1. 下载 `html/` 文件夹中的任意 `.html` 文件
2. 双击用浏览器打开
3. 完成 ✅ （无需安装任何东西）

**跨平台：** Windows / Mac / Linux 均可使用  
**离线可用：** 不需要网络  
**数据本地：** 使用 localStorage 存储，不上传任何数据

---

## 📊 数据来源

- **期刊：** MISQ, ISR, JMIS, JAIS
- **时间范围：** 2015-2025
- **数据源：** [OpenAlex API](https://openalex.org)
- **论文总量：** 3070篇（按引用量排序）
- **识别方法：** 关键词匹配（理论、变量、方法、领域）

---

## 📖 各工具详细说明

### 📊 理论图谱
- 22个IS核心理论（TAM、UTAUT、DOI、Trust、RBV等）
- 43个关键变量
- 点击变量 → 显示相关理论、中介作用、调节作用
- 力导向网络可视化

### 🗺️ 选题地图
- **趋势分析：** 🔥爆发增长 / 📈上升 / ➡️稳定 / 📉下降
- **领域热力图：** 领域×年份 交叉表
- **方法分布：** 实验(18%)、问卷/SEM(14.7%)、案例(8.3%)...
- **选题空白：** 421个未被探索的理论×领域组合

### 🌌 变量宇宙
每个变量包含：
- 中英文定义
- 维度划分
- 经典量表（题数、来源）
- 前因变量 → 后果变量
- 中介 / 调节变量
- 经典文献

### 📐 模型绘图器
- 拖拽矩形/菱形/椭圆到画布
- 从节点边缘拖出连线（自动箭头）
- 路径系数标注
- 水平/垂直对齐 + 等距分布
- 导出：PNG白底 / PNG透明 / SVG矢量

### 📋 决策记录器
记录每次重要决定：
- 为什么选这个选题？
- 为什么投这个期刊？
- 为什么用这个方法？
- 当时考虑过什么其他选项？

### 🏢 选题仓库
四类条目管理：
- 💡 灵感（洗澡时的idea）
- ❓ 问题（发现的research gap）
- 📊 变量（想研究的construct）
- 📖 理论（能用的理论框架）
- 条目互相关联 → 组合出完整选题

---

## 🔧 开发

```bash
# 数据收集
python fetch_openalex.py

# 分析处理
python analyze_topics.py

# 生成可视化
python build_v3.py
python build_topic_map.py
python build_vu2.py
python build_d4.py
python build_dr.py
python build_repo.py
```

**依赖：** Python 3.8+ （仅用于数据处理，最终HTML无依赖）

---

## 📁 项目结构

```
├── html/                          # 可直接使用的HTML工具
│   ├── 管理学理论图谱.html
│   ├── 选题地图.html
│   ├── variable_universe.html
│   ├── model_diagrammer.html
│   ├── decision_recorder.html
│   └── topic_repo.html
├── data/                          # 原始数据
│   ├── full_papers.json           # 3070篇论文原始数据
│   ├── topic_map_db.json          # 选题地图处理数据
│   └── variable_universe.json     # 变量宇宙数据库
└── scripts/                       # 数据处理脚本
    ├── fetch_openalex.py
    ├── analyze_topics.py
    └── build_*.py
```

---

## ⭐ 特别适合

- 📝 **博士生** — 选题、文献综述、理论框架搭建
- 🔬 **研究者** — 快速了解领域全貌、发现研究空白
- 📊 **写论文** — 绘制研究模型、梳理变量关系
- 🎯 **投稿决策** — 分析期刊偏好、判断领域热度

---

## 📜 License

MIT

---

## 🙏 数据致谢

- [OpenAlex](https://openalex.org) — 开放学术数据
- MISQ, ISR, JMIS, JAIS — 信息系统领域四大顶刊
