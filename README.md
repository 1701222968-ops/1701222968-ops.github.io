# 具身智能团队 · 团队网站

静态站点（纯 HTML / CSS / JS，无构建步骤），可直接部署到 GitHub Pages。

```
team-site/
├─ index.html          首页：定位、闭环、主攻方向、案例、平台、合作
├─ cases.html          项目案例（4 个主案例 + 2 个补充）
├─ capabilities.html   技术栈、数据质量、硬件平台
├─ team.html           团队原则与组织方式
├─ contact.html        联系方式、可承接项目、合作流程
├─ assets/
│  ├─ css/style.css
│  ├─ js/main.js
│  └─ img/             真实图片放这里（当前为空，页面自动使用 ph/ 占位图）
│     └─ ph/           设计占位图（自动生成，可删除）
└─ tools/make_placeholders.py
```

## 本地预览

```bat
cd team-site
python -m http.server 8080
```

打开 http://127.0.0.1:8080

## 图片清单（把文件放进 `assets/img/`，文件名必须一致）

> 统一要求：横图、JPG、长边 ≥1600px、正常曝光，不要加滤镜和文字。
> 页面会在图片缺失时自动显示同尺寸占位图，补图后刷新即可生效。

| # | 文件名 | 比例 | 拍什么 |
|---|--------|------|--------|
| 01 | `hero-main.jpg` | 16:9 | 首页大图：团队工作现场 / 机器人特写，画面偏暗、有空间感，右侧留白更好 |
| 02 | `case1-rig.jpg` | 4:3 | Piper 主从臂 + 4 路相机采集台全景 |
| 03 | `case1-task.jpg` | 4:3 | USB / 电源插头插入动作特写 |
| 04 | `case2-robot.jpg` | 4:3 | 双臂履带机器人全貌 |
| 05 | `case2-scene.jpg` | 4:3 | 工厂场景 / 周转箱搬运测试 |
| 06 | `case3-g1.jpg` | 4:3 | 宇树 G1 实拍（蓝脸银白机身） |
| 07 | `case3-sim.jpg` | 4:3 | G1 的 MuJoCo 仿真截图 |
| 08 | `case3-suit.jpg` | 4:3 | 动捕服产品展示（挂拍 / 细节均可） |
| 09 | `case4-mocap.jpg` | 4:3 | 智元灵犀 X1 与操作者（动捕服旁） |
| 10 | `case4-x1.jpg` | 4:3 | 智元灵犀 X1 硬件特写（黑色机身） |
| 11 | `case4-console.jpg` | 16:9 | X1 开发控制台 / 调试界面截图 |
| 12 | `case5-car.jpg` | 4:3 | 多功能小车（差速底盘 + 机械臂） |
| 13 | `case6-lab.jpg` | 4:3 | 采集台 / 实验室一角 |

注意事项：

- 有人物出镜的照片，请确认本人同意用于公开展示。
- 工厂客户现场照片，请确认可对外发布并做必要脱敏（设备铭牌、工位信息）。
- 上线前把联系页的「待填写」改成真实邮箱 / 电话。

## 部署到 GitHub Pages

方式一：用户主页仓库（推荐，地址最短）

```bat
git init
git add .
git commit -m "team site"
git branch -M main
git remote add origin https://github.com/<用户名>/<用户名>.github.io.git
git push -u origin main
```

推送后在仓库 Settings → Pages 中确认 Source 为 `Deploy from a branch` / `main` / `/ (root)`。
访问 `https://<用户名>.github.io/`。

方式二：项目仓库

仓库名任意（例如 `team-site`），Pages 选 `main` / `/ (root)`，访问
`https://<用户名>.github.io/team-site/`。

## 修改文案

所有文字直接写在 HTML 里，搜索关键词即可定位。证书、人数、成功率等文档中标注
【待补充】的数字，当前版本均未编造，补数据后再加入。
