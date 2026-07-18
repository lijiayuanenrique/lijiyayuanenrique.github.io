#!/usr/bin/env python3
"""Translate English UI strings to Chinese in index.html"""
import re

path = r'C:\Users\jiayuanLI\AppData\Local\Temp\lijiayuanenrique.github.io\index.html'
with open(path, 'r', encoding='utf-8') as f:
    html = f.read()

replacements = [
    # Meta / Title
    ('李家源｜AI-Native Execution System', '李家源｜AI 原生执行系统'),
    # Nav
    ('Open to meaningful opportunities', '开放优质机会合作'),
    # Hero kicker
    ('AI-native operations · reliable execution · 2026', 'AI 原生运营 · 可靠执行 · 2026'),
    # Hero tags
    ('1000+ FLIGHTS / ZERO INCIDENT', '1000+ 架次 / 零事故'),
    ('50+ MISSIONS / ZERO DELAY', '50+ 任务 / 零延误'),
    ('AI WORKFLOW PRACTICE', 'AI 工作流实践'),
    # AI Core HUD
    ('EXECUTION CORE / V26.07', '执行核心 / V26.07'),
    ('<strong><i></i> ONLINE</strong>', '<strong><i></i> 在线</strong>'),
    ('discipline × logic × communication', '纪律 × 逻辑 × 沟通'),
    ('SYS 100%', '系统 100%'),
    # Data labels
    ('data-label="RISK_CONTROL"', 'data-label="风险控制"'),
    ('data-label="TASK_ENGINE"', 'data-label="任务引擎"'),
    ('data-label="DOC_SYSTEM"', 'data-label="文档系统"'),
    ('data-label="AI_COPILOT"', 'data-label="AI 协同"'),
    # Core data panel
    ('<div>EXECUTION<strong', '<div>执行<strong'),
    ('<div>RISK INDEX<strong', '<div>风险指数<strong'),
    ('<div>RESPONSE<strong', '<div>响应<strong'),
    ('<strong id="telemetry2">LOW</strong>', '<strong id="telemetry2">低</strong>'),
    # Scroll cue
    ('SCROLL TO EXPLORE', '向下浏览'),
    # Metrics section
    ('01 / Flight operations', '01 / 飞行运营'),
    ('02 / Executive support', '02 / 高管支持'),
    ('03 / Technical support', '03 / 技术支持'),
    ('<span>VERIFIED</span>', '<span>已验证</span>'),
    # Kernel section
    ('01 / EXECUTION KERNEL', '01 / 执行内核'),
    ('LJY / OPERATING CONSOLE', 'LJY / 操作控制台'),
    ('<strong>READY</strong>', '<strong>就绪</strong>'),
    # Experience section
    ('02 / TRACK RECORD', '02 / 真实经历'),
    # AI Stack section
    ('03 / AI CO-PILOT', '03 / AI 协同'),
    ('<span>ACTIVE</span>', '<span>活跃</span>'),
    ('CHATGPT / DRAFT', 'ChatGPT / 草拟'),
    ('DEEPSEEK / REASON', 'DeepSeek / 推理'),
    ('GEMINI / MULTIMODAL', 'Gemini / 多模态'),
    ('HUMAN / DECISION', '人工 / 决策'),
    # Capabilities section
    ('04 / CAPABILITIES', '04 / 能力体系'),
    # Contact section
    ('05 / CONTACT', '05 / 联系'),
    ('<span>Email</span>', '<span>邮箱</span>'),
    ('<span>Phone</span>', '<span>电话</span>'),
    ('<span>Resume</span>', '<span>简历</span>'),
    # Footer
    ('AI-Native Personal Profile', 'AI 原生个人主页'),
    ('Built for clarity, reliability and meaningful collaboration.', '为清晰、可靠和有意义的协作而构建。'),
    # Boot screen
    ('Initializing AI-native profile', '正在初始化 AI 原生主页'),
    # Telemetry data (in JS)
    ("'SYSTEM ONLINE'", "'系统在线'"),
    ("'EXECUTION 98.4%'", "'执行 98.4%'"),
    ("'RISK CONTROL ACTIVE'", "'风险控制 活跃'"),
    ("'AI COPILOT READY'", "'AI 协同 就绪'"),
    ("'DOCUMENT ENGINE ONLINE'", "'文档引擎 在线'"),
    ("'ZERO INCIDENT MINDSET'", "'零事故意识'"),
    ("'CLEAR COMMUNICATION'", "'清晰沟通'"),
    ("'MISSION LOOP CLOSED'", "'任务闭环'"),
]

count = 0
for old, new in replacements:
    if old in html:
        html = html.replace(old, new)
        count += 1
    else:
        print(f'WARNING: not found: {old[:60]}')

with open(path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f'Done. {count}/{len(replacements)} replacements applied.')
