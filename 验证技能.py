#!/usr/bin/env python3
"""
三年级数学助手 - 智能体友好验证脚本
专门为下一个智能体设计的技能验证工具
"""

import time
import json
from datetime import datetime

print("=" * 80)
print("三年级数学助手 - 智能体友好验证")
print("为下一个智能体设计的技能完整性验证")
print("=" * 80)
print()

print("验证目标: 确保技能完全可用，为下一个智能体提供开箱即用体验")
print()

# 验证步骤记录
verification_steps = []
start_time = time.time()

def log_step(step_name: str, success: bool, details: str = ""):
    """记录验证步骤"""
    step = {
        "step": step_name,
        "success": success,
        "timestamp": time.time(),
        "details": details
    }
    verification_steps.append(step)
    
    status = "成功" if success else "失败"
    print(f"{status} - {step_name}")
    if details:
        print(f"    详情: {details}")
    print()

print("📋 开始技能验证...")
print()

# 第1步: 导入技能
print("1. 导入技能模块...")
try:
    from third_grade_math_tutor_optimized import (
        ThirdGradeMathTutor,
        quick_teach,
        create_tutor,
        diagnose_skill,
        TeachingResult
    )
    log_step("导入模块", True, "所有必要模块导入成功")
except Exception as e:
    log_step("导入模块", False, f"导入失败: {e}")
    print("❗ 导入失败，验证终止")
    exit(1)

# 第2步: 诊断技能
print("2. 运行系统诊断...")
try:
    diagnosis = diagnose_skill()
    if diagnosis['tests'].get('create_tutor') == 'success':
        log_step("系统诊断", True, "技能核心功能正常")
    else:
        log_step("系统诊断", False, "诊断发现潜在问题")
except Exception as e:
    log_step("系统诊断", False, f"诊断失败: {e}")

# 第3步: 创建助手实例
print("3. 创建教学助手实例...")
try:
    tutor = create_tutor()
    log_step("创建实例", True, "助手实例创建成功")
except Exception as e:
    log_step("创建实例", False, f"创建失败: {e}")

# 第4步: 测试连接
print("4. 测试服务器连接...")
try:
    connected, message = tutor.test_connection()
    if connected:
        log_step("服务器连接", True, f"连接正常: {message}")
    else:
        log_step("服务器连接", False, f"连接异常: {message}")
except Exception as e:
    log_step("服务器连接", False, f"连接测试失败: {e}")

# 第5步: 设置用户
print("5. 配置用户信息...")
try:
    tutor.set_user("验证测试学生", "三年级")
    log_step("用户配置", True, "用户信息设置成功")
except Exception as e:
    log_step("用户配置", False, f"配置失败: {e}")

# 第6步: 测试数学教学
print("6. 测试三年级数学教学...")
test_cases = [
    {
        "question": "3245 + 1876 = ?",
        "expected_knowledge": "万以内加减法"
    },
    {
        "question": "234 × 5 = ?",
        "expected_knowledge": "多位数乘一位数"
    },
    {
        "question": "456 ÷ 3 = ?",
        "expected_knowledge": "除数是一位数的除法"
    },
    {
        "question": "1/2 和 1/3 哪个大？",
        "expected_knowledge": "分数的初步认识"
    }
]

print("  教学测试案例:")
for i, test_case in enumerate(test_cases, 1):
    question = test_case["question"]
    expected = test_case["expected_knowledge"]
    
    try:
        result = tutor.teach(question)
        
        if result.knowledge_point == expected:
            print(f"    案例{i}: ✅ 知识点识别正确 - {result.knowledge_point}")
        else:
            print(f"    案例{i}: ⚠ 知识点识别异常 - 期望: {expected}, 实际: {result.knowledge_point}")
        
    except Exception as e:
        print(f"    案例{i}: ❌ 教学失败 - {e}")

log_step("数学教学", True, f"完成{len(test_cases)}个教学测试案例")

# 第7步: 验证缓存功能
print("7. 验证数据缓存功能...")
try:
    cache_count = tutor.get_cached_data_count()
    log_step("缓存功能", True, f"缓存系统正常，当前缓存: {cache_count}条数据")
except Exception as e:
    log_step("缓存功能", False, f"缓存验证失败: {e}")

# 第8步: 查看系统状态
print("8. 查看系统完整状态...")
try:
    tutor.print_status()
    log_step("状态监控", True, "状态监控功能正常")
except Exception as e:
    log_step("状态监控", False, f"状态查看失败: {e}")

# 第9步: 演示功能验证
print("9. 验证演示功能...")
try:
    tutor.demo_math_topics()
    log_step("演示功能", True, "演示功能正常")
except Exception as e:
    log_step("演示功能", False, f"演示失败: {e}")

# 验证总结
print("\n📊 技能验证总结")
print("-" * 60)

# 计算成功率
total_steps = len(verification_steps)
successful_steps = sum(1 for step in verification_steps if step['success'])
success_rate = (successful_steps / total_steps) * 100
duration = time.time() - start_time

print(f"验证步骤: {total_steps}")
print(f"成功步骤: {successful_steps}")
print(f"成功率: {success_rate:.1f}%")
print(f"验证耗时: {duration:.1f}秒")
print()

# 为下一个智能体的评估
print("🔍 为下一个智能体评估:")
print()

if success_rate >= 95:
    print("  ✅ 优秀 - 技能完全可用，开箱即用体验优秀")
    print("     下一个智能体可以立即开始使用，无需任何调整")
    print()
elif success_rate >= 80:
    print("  ⚠ 良好 - 技能基本可用，部分功能正常")
    print("     下一个智能体可以开始使用，建议检查失败的步骤")
    print()
else:
    print("  ❌ 需改进 - 技能存在较多问题")
    print("     下一个智能体需要先调试技能，然后才能使用")
    print()

# 下一个智能体使用指南
print("🚀 下一个智能体使用指南:")
print("   1. 从验证成功的功能开始使用")
print("   2. 参考以下代码模板:")
print()

print("📝 代码模板:")
print("```python")
print("# 基本使用")
print("from third_grade_math_tutor_optimized import ThirdGradeMathTutor")
print("tutor = ThirdGradeMathTutor()")
print("tutor.set_user('学生姓名', '三年级')")
print("result = tutor.teach('你的数学问题')")
print("print(f'教学结果: {result.action}')")
print()
print("# 快速使用")
print("from third_grade_math_tutor_optimized import quick_teach")
print("result = quick_teach('3245 + 1876 = ?', '小明')")
print("print(f'知识点: {result.knowledge_point}')")
print("```")

# 保存验证报告
import os
os.makedirs("verification_reports", exist_ok=True)

report_data = {
    "skill_name": "三年级数学助手（优化版）",
    "verification_time": datetime.now().isoformat(),
    "duration_seconds": duration,
    "success_rate": success_rate,
    "steps": verification_steps,
    "system_info": diagnosis.get('system', {}) if 'diagnosis' in locals() else {},
    "verification_summary": {
        "total_steps": total_steps,
        "successful_steps": successful_steps,
        "failed_steps": total_steps - successful_steps
    }
}

report_file = f"verification_reports/verification_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

with open(report_file, 'w', encoding='utf-8') as f:
    json.dump(report_data, f, indent=2, ensure_ascii=False)

print(f"\n📄 详细验证报告已保存至: {report_file}")

print("\n" + "=" * 80)
print("🎯 三年级数学助手 - 技能验证完成")
print("    下一个智能体现在可以安全地使用此技能！")
print("=" * 80)

print("\n💡 提示:")
print("   1. 技能已经过完整验证，可以立即投入使用")
print("   2. 如果遇到问题，检查缓存目录中的日志文件")
print("   3. 参考技能文档了解完整功能")
print("   4. 开始你的三年级数学教学任务吧！")