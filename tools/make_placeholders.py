# -*- coding: utf-8 -*-
"""生成站点用的图片占位 SVG。真实照片放进 assets/img/ 后会自动替换。"""
import os

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "img", "ph")
FONT = "'Microsoft YaHei','PingFang SC','Noto Sans SC',sans-serif"
MONO = "Consolas,'Cascadia Mono',monospace"

SIZES = {
    "16:9": (1600, 900),
    "3:2": (1600, 1067),
    "4:3": (1600, 1200),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def image_svg(w, h, idx, title, sub, ratio):
    cx, cy = w / 2, h / 2
    cam_w, cam_h = 108, 78
    cam_y = cy - 96
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0A1019"/><stop offset="1" stop-color="#0C1420"/>
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="38%" r="55%">
      <stop offset="0" stop-color="#4C8DFF" stop-opacity=".16"/>
      <stop offset="1" stop-color="#4C8DFF" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ac" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#4C8DFF"/><stop offset="1" stop-color="#22D3EE"/>
    </linearGradient>
    <pattern id="grid" width="56" height="56" patternUnits="userSpaceOnUse">
      <path d="M56 0H0V56" fill="none" stroke="#FFFFFF" stroke-opacity=".045" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" fill="url(#grid)"/>
  <rect width="{w}" height="{h}" fill="url(#glow)"/>

  <!-- 四角标记 -->
  <g stroke="#22D3EE" stroke-opacity=".55" stroke-width="2" fill="none">
    <path d="M40 74V40h34"/><path d="M{w-74} 40h34v34"/>
    <path d="M40 {h-74}v34h34"/><path d="M{w-74} {h-40}h34v-34"/>
  </g>

  <!-- 序号 -->
  <text x="46" y="{h-116}" font-family="{MONO}" font-size="118" fill="#FFFFFF" fill-opacity=".07" font-weight="700">{idx:02d}</text>

  <!-- 相机图标 -->
  <g transform="translate({cx - cam_w/2},{cam_y})" fill="none" stroke="url(#ac)" stroke-width="2.4" stroke-linecap="round">
    <rect x="0" y="10" width="{cam_w}" height="{cam_h-10}" rx="10" stroke-opacity=".85"/>
    <path d="M30 10 L38 0 h28 l8 10" stroke-opacity=".85"/>
    <circle cx="{cam_w/2}" cy="{10 + (cam_h-10)/2}" r="19" stroke-opacity=".9"/>
    <circle cx="{cam_w/2}" cy="{10 + (cam_h-10)/2}" r="8" stroke-opacity=".55"/>
    <circle cx="{cam_w-16}" cy="22" r="2.6" fill="#22D3EE" stroke="none" fill-opacity=".9"/>
  </g>

  <!-- 文案 -->
  <text x="{cx}" y="{cy + 78}" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="600" fill="#E9EDF5">{esc(title)}</text>
  <text x="{cx}" y="{cy + 122}" text-anchor="middle" font-family="{MONO}" font-size="17" letter-spacing="1" fill="#7E889C">替换 assets/img/{esc(sub)} · {ratio}</text>

  <!-- 底部标签 -->
  <g opacity=".55">
    <rect x="40" y="40" width="212" height="30" rx="6" fill="none" stroke="#FFFFFF" stroke-opacity=".18"/>
    <text x="56" y="60" font-family="{MONO}" font-size="12" letter-spacing="2" fill="#FFFFFF" fill-opacity=".6">IMAGE PLACEHOLDER</text>
  </g>
  <text x="{w-40}" y="{h-44}" text-anchor="end" font-family="{MONO}" font-size="12" letter-spacing="2" fill="#FFFFFF" fill-opacity=".28">EMBODIED INTELLIGENCE</text>
</svg>
"""


def main():
    os.makedirs(BASE, exist_ok=True)

    specs = [
        ("hero-main", "16:9", "团队工作现场 / 机器人特写", "hero-main.jpg"),
        ("case1-rig", "4:3", "Piper 主从臂采集台", "case1-rig.jpg"),
        ("case1-task", "4:3", "USB / 电源插头插入特写", "case1-task.jpg"),
        ("case2-robot", "4:3", "双臂履带机器人", "case2-robot.jpg"),
        ("case2-scene", "4:3", "工厂场景 / 周转箱", "case2-scene.jpg"),
        ("case3-g1", "4:3", "宇树 G1 实拍", "case3-g1.jpg"),
        ("case3-sim", "4:3", "G1 仿真重定向画面", "case3-sim.jpg"),
        ("case3-suit", "4:3", "动捕服产品展示", "case3-suit.jpg"),
        ("case4-mocap", "4:3", "智元 X1 与操作者", "case4-mocap.jpg"),
        ("case4-x1", "4:3", "智元 X1 硬件特写", "case4-x1.jpg"),
        ("case4-console", "16:9", "X1 开发控制台", "case4-console.jpg"),
        ("case5-car", "4:3", "多功能小车", "case5-car.jpg"),
        ("case6-lab", "4:3", "采集台 / 实验室", "case6-lab.jpg"),
    ]

    for i, (name, ratio, title, file) in enumerate(specs, start=1):
        w, h = SIZES[ratio]
        svg = image_svg(w, h, i, title, file, ratio)
        with open(os.path.join(BASE, name + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg)

    print("generated:", len(specs), "placeholders ->", BASE)


if __name__ == "__main__":
    main()
