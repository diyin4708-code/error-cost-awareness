#!/usr/bin/env python3
"""
代价意识 — 操作前检查脚本
在涉及金钱/时间的操作前运行，确认安全
"""
import sys, os

RULES = {
    "trade": "交易操作：确认信号强度、确认全仓/止损、确认账户余额",
    "api_paid": "付费API：先查官方文档，确认免费/收费",
    "install": "技能安装：四个渠道同时搜(ClawHub/GitHub/web/x-search)",
    "network": "网络操作：失败2次即回退，换方案",
}

def check(action_type):
    if action_type in RULES:
        print(f"⚠️  操作: {action_type}")
        print(f"📋 检查项: {RULES[action_type]}")
        print(f"⏸  请先确认以上检查项通过后再继续")
        return True
    return False

if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else "trade"
    if not check(action):
        print(f"未知操作类型: {action}")
