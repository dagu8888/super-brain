---
name: game_studio
description: 网页游戏选栈与工作流路由（适配自 OpenAI 官方 game-studio 插件）：2D 默认 Phaser，3D 默认 Three.js / React Three Fiber，GLB 为交付格式；核心循环、UI 面、资产管线、试玩闭环。做网页游戏或 Space 游戏时用。触发词：「做个游戏」「网页游戏」「Phaser」「Three.js 游戏」。
---

# 网页游戏工作室 · 选栈与路由

来源：OpenAI 官方 `game-studio` 插件（openai/plugins，MIT v0.1.2；9 个子技能 + 16 份参考 + 3 个精灵图脚本，无 hooks 无 MCP），学习收件箱条目 62 适配。方法蒸馏、自己的话；子技能与参考的细节按需从上游取。

## 不对称的默认口径（先记住）

- **2D 是最强执行路径**，默认 Phaser——除非他明确要 3D、Three.js、React Three Fiber 或着色器优先。
- **3D 只有一个钦定生态**：纯 TypeScript/Vite 用原生 Three.js，React 宿主用 React Three Fiber，交付资产格式默认 GLB/glTF 2.0。
- 共享的架构、UI、试玩实践两边通用。
- Babylon.js / PlayCanvas 被问到时诚实比较，但代码生成默认仍是 Three.js / R3F，除非他明确选别的。

## 先分类，再动手

1. `2D 默认`：Phaser、精灵图、瓦片地图、俯视角、横版、网格战术、动作平台。
2. `3D + 纯 TS/Vite`：命令式场景控制、引擎式主循环、非 React、直接 Three.js。
3. `3D + React`：React 宿主产品面、声明式场景组合、共享 React 状态、UI 重的 3D。
4. `3D 资产管线`：GLB/glTF、纹理打包、压缩、LOD、运行时资产体积。
5. `替代引擎`：Babylon.js / PlayCanvas 的比较与生态适配问题。
6. `共享`：核心循环设计、前端方向、存档/调试/性能边界、浏览器 QA。

分类完立刻进对应专项（上游子技能：web-game-foundations / phaser-2d-game / three-webgl-game / react-three-fiber-game / web-3d-asset-pipeline / game-ui-frontend / sprite-pipeline / game-playtest），但全程保持一份连贯计划，引擎、UI、资产、QA 的决定不许各走各的。

## 默认工作流

1. 锁死游戏幻想与玩家动词。
2. 定义核心循环、失败态、成长线、目标单局时长。
3. 选实现轨道（按上面口径）。
4. 早定 UI 面：网页游戏通常需要 DOM 的 HUD 与菜单层，哪怕战场是 canvas/WebGL；3D 脚手架默认低干扰 HUD，保战场、次要面板折叠。
5. 定资产工作流：2D 角色与特效走精灵图管线；3D 模型、纹理与交付格式走资产管线。
6. 以试玩闭环收尾，没试玩不许称生产就绪。

## 产出口径

- 规划类请求：给游戏专属计划——选栈、玩法循环、UI 面、资产工作流、测试办法。
- 实现类请求：选栈在文件结构与代码边界上一眼可见。
- 混合请求：守住 2D Phaser 优先的默认，除非他开口要别的。

## 上游参考索引（按需取）

仓库 `openai/plugins`，目录 `plugins/game-studio/references/`：engine-selection、threejs-stack、react-three-fiber-stack、web-3d-asset-pipeline、threejs-vanilla-starter、react-three-fiber-starter、frontend-prompts、playtest-checklist，另有 phaser-architecture、sprite-pipeline、rapier-integration-starter、gltf-loading-starter、three-webgl-architecture、three-hud-layout-patterns、webgl-debugging-and-performance、alternative-3d-engines。精灵图脚本在 `plugins/game-studio/scripts/`（预览表、条带规范化、编辑画布），grep 过无外联。

## 与他的资产的关系

Space 里做游戏的选栈口径；与 `apple_design`（条目 61）的 UI 评审、`diagram_design` 的图表风互补。真要开工做游戏时，先按本技能分类选栈，再取对应子技能细节。
