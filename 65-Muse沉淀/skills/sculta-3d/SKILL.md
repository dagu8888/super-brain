# Sculta (原 Forma) — 纯 Rust 无头 3D 建模引擎

> 前名 Forma，2026-12 初改名 Sculta。仓库 `wrong-nebula/sculta`（12,481★，GPL-3.0），npm 包 `sculta-3d`。本地已部署：`~/workspace/sculta/`（`npm install sculta-3d`，0.4.6 WASM 版），实测法兰件 133ms 出 GLB+PNG+SVG+3MF，水密 WT=ok、0 非流形。

## 它是什么，不是什么

- 是：用几行 `Sculta-Pipe` 脚本做参数化实体建模（盒/柱/球 → 倒角/抽壳/布尔切割/螺纹/放样），零 GPU、内存 6–14MB，替代无头 Blender 的建模+布尔+预览流程。导出 GLB / STEP（解析 B-Rep，已对 OpenCASCADE 8.0 验过）/ 3MF / STL / OBJ / SVG 蓝图 / PNG 四视图。
- 不是：照片转 3D 生成器。它不看图、不生成形象——头像照片转全彩 3MF 那种活它干不了，那个仍需生成式模型（要 GPU 或付费额度）。别拿它当生成式 3D 用。
- 性能数据（作者自测，6 个任务、12 个模型，小样本，标为厂商说法）：比 `bpy` 少 3.49× token，P@3 通过率 95.5% vs 79.1%。

## 本地用法

```bash
cd ~/workspace/sculta
./node_modules/.bin/sculta-3d eval --strict --out part.glb --render part.png --draw part.svg script.forma
./node_modules/.bin/sculta-3d eval --strict --out part.3mf script.forma   # 3MF 导出
./node_modules/.bin/sculta-3d inspect part.stl   # 几何事实：平面/孔/壁厚/亏格
./node_modules/.bin/sculta-3d lint --json script.forma
./node_modules/.bin/sculta-3d spec               # ~485 token 的语言速查
```

MCP（4 个工具 eval/inspect/tx/export，约 900 token）：`npx -y -p sculta-3d sculta-mcp`，stdio。

## Sculta-Pipe 速记

```
flange = box(4, 2, 0.4)
  | mat("brushed_steel", color=(0.55, 0.68, 0.85), metallic=0.9, roughness=0.25)
  | cut(cyl(0.5, 1))
  | cut(cyl(0.25, 1), at=[(-1.4,-0.5,0), (-1.4,0.5,0), (1.4,-0.5,0), (1.4,0.5,0)])
section(flange, 0.0)
```

- 语义选择器代替顶点序号：`vertical`、`top_rim`、`bottom_rim`、`outer_rim`、`top`、`sides`。
- 常用算子：`box/cyl/sphere`、`cut/union`、`bevel`、`shell`、`subdivide`（Catmull-Clark）、`pipe/loft/thread/sweep/text3d`、`pattern_linear/pattern_radial`、`decimate(0.5)`。
- 单位：`units("mm")`，默认米；3MF/STEP 带单位，GLB 换算成米。
- `--strict` 默认流形检查；`eval` 输出给水密 WT / 非流形 NM / 体积 / 包围盒，WT≠ok 就别往下传。

## 边界与注意

- GPL-3.0：自己用没问题；商用分发、闭源产品集成前先核许可。
- STEP 导出是解析 B-Rep（平面/圆柱/圆锥/球面/圆环面 + 精确边），但变形/导入网格走平面片缝合——不是全能 CAD 内核。
- 沙箱部署会随虚拟机更换丢失；要长期用，推到他家电脑（Trae/DSH）再装一份，同样 `npm install sculta-3d` 即可。
- 仓库自带 `SKILL.md` / `AGENTS.md` / `docs/agent-setup.md`，深入用法以仓库为准；本技能只记本地部署与常用口令。
