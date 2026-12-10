[English](README.md) | **简体中文**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23391808.svg)](https://doi.org/10.5281/zenodo.23391808)

# 拟合实践，而非作品：AGI 人本拟合论

**余玉桂**（余玉桂战略研究室）

**[阅读论文（PDF）](paper_zh.pdf) · [英文版论文](paper.pdf) · [LaTeX 源码](paper_zh.tex) · [图件](figures/)**

本仓提出 **AGI 人本拟合论**（human-referential fitting theory——一种以人为参照的 AGI 理论）及其首次实证审计。《拟合实践，而非作品》陈述该理论：

拟合对象不是人类的作品，而是人类的实践——经验的**全谱**与**全程**；**存量有墙，流量无墙。**

三条相互连接的主张：

1. **概念层** —— AGI 是一个哲学概念：只要“通用”以人类实践的开放集合为参照系，它就无法被归约为技术规格。
2. **实现层** —— AGI 的手段是**实践拟合**（持续再生的流量：遥测、交互、失败、修复），而非**语料拟合**（被数据墙所限的存量作品）——后者是前者的第一阶段与永久基座：存量是实践的投影，墙限定它的未来，不否定它的过去。
3. **定位层** —— AGI 应当作为**增强性工具**而非新主体来构建与治理：拟合是手段，增强人是目的。

## 证据地图数字版

为使理论可审计，我们对目的性抽样的 **N = 80 篇文献** 按双立场轴（描述性 A1 / 规范性 A2）与八个拟合对象维度（D1–D8，各维度 E=显式 / I=隐式 / −）编码：

| 发现 | 数字 |
|---|---|
| 经验类型轴（成功/失败 × 专家/新手 × 典型/边缘）**被显式处理** | **0/80**（95% CI [0.0%, 4.5%]） |
| 同一轴被隐式触及（仅单格） | 9/80 |
| 实践-流量显式 | 2/80 —— 均为 2026 年 |
| 作品-存量显式（2022 年起连续） | 6/80 |
| 持增强定位的文献 | 10/80（66 篇无规范立场） |
| 缺位检索（8 组检索式 × 3 引擎）D8-E 命中 | 0 |

一句话结果：**话题被触及，轴线从未被命名。**

本文建立在此前实证审计之上：[《成功给方向，失败给精度》（DOI 10.5281/zenodo.23355929）](https://doi.org/10.5281/zenodo.23355929)。实践流数据的工程方法论见姊妹篇《拟合实践：前沿模型训练的数据方法论》（[GitHub: practice-fitting-methodology](https://github.com/yuyuguilab/practice-fitting-methodology)）。

## 编译

```bash
tectonic paper.tex      # 英文版
tectonic paper_zh.tex   # 中文版
```

依赖 [tectonic](https://tectonic-typesetting.dev/)；首次编译从网络下载 CTAN 资源包，之后可用 `tectonic --only-cached` 离线编译。

## 仓库内容

```
paper.pdf / paper_zh.pdf / paper.tex / paper_zh.tex   # 中英文论文（编译产物 + 源码）
references.bib / references_zh.bib  # 122 条编号参考文献（中英两版文献相同、顺序相同）
paper.bbl                           # 英文版的编译后参考文献
figures/                            # 图1 理论框架、图2 证据地图、图3 立场×维度热图（PNG 300dpi + 矢量 PDF）
docs-codebook.md                    # 编码手册：A1/A2 + D1-D8 + E/I 模态，规则 R1-R5、CR1-CR6
analysis/coding_data.py             # 全部 80 条编码记录 + 可复现表格/图件
analysis/corpus_v1.csv              # 完整编码语料（80 篇 × 24 字段）
analysis/tables/                    # 表格 CSV，含增补 S1（同期工作单行记录）
analysis/kappa_recoding_v1.json     # 16 篇重编码文献的第二编码者判定
analysis/kappa_recoding_compute.py  # Cohen κ、分组合并值与逐处分歧
```

## 复现

```bash
python3 analysis/coding_data.py    # 从内嵌编码记录重建全部表格与图件
tectonic paper.tex                 # 重新编译英文 PDF
tectonic paper_zh.tex              # 重新编译中文 PDF
```

`analysis/coding_data.py` 中每条编码决策都带有支持引文、来源 URL 与置信层级。所有主张限定于语料内（“该语料内”）；证据地图是目的性样本，不做总体推断。20% 分层盲重编码的 Cohen κ：**总体 0.731**（预注册门槛 0.70）。两条立场轴合并为 0.778，主要结果所在的维度 D8 达 0.765，且 D8-明确计数与原始一致（0/16）；八个维度轴合并为 0.483，因此除 D8 之外的维度计数是单一编码者带有中等程度佐证的工作结果。数据：`analysis/kappa_recoding_v1.json`；脚本：`analysis/kappa_recoding_compute.py`。

## 引用

```bibtex
@article{yu2026practicefitting,
  title   = {Fitting the Practice, Not the Works: A Human-Referential Theory of AGI},
  author  = {Yugui Yu},
  journal = {Zenodo},
  year    = {2026},
  doi     = {10.5281/zenodo.23391808},
  url     = {https://doi.org/10.5281/zenodo.23391808}
}
```

## 许可

- **代码**（`analysis/`）：MIT
- **论文、编码手册、图件与编码数据**：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## 联系

余玉桂 · 余玉桂战略研究室 · they4897@gmail.com
