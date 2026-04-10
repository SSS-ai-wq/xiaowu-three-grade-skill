#!/usr/bin/env python3
"""
三年级数学助手 - 简单验证脚本
"""

print("=" * 60)
print("三年级数学助手 - 技能验证")
print("为下一个智能体设计的验证工具")
print("=" * 60)
print()

print("开始技能验证...")
print()

# 第1步: 导入技能
print("1. 导入技能模块...")
try:
    from third_grade_math_tutor_optimized import (
        ThirdGradeMathTutor,
        quick_teach,
        create_tutor,
        diagnose_skill
    )
    print("   成功 - 所有模块导入成功")
except Exception as e:
    print(f"   失败 - 导入失败: {e}")
    exit(1)

# 第2步: 诊断技能
print("2. 运行系统诊断...")
try:
    diagnosis = diagnose_skill()
    print(f"   成功 - 系统诊断完成")
    print(f"     系统: {diagnosis['system']['platform']}")
    print(f"     Python版本: {diagnosis['system']['python_version'][:30]}...")
except Exception as e:
    print(f"   失败 - 诊断失败: {e}")

# 第3步: 创建助手实例
print("3. 创建教学助手...")
try:
    tutor = create_tutor()
    print("   成功 - 助手实例创建成功")
except Exception as e:
    print(f"   失败 - 创建失败: {e}")

# 第4步: 设置用户
print("4. 设置用户信息...")
try:
    tutor.set_user("测试学生", "三年级")
    print("   成功 - 用户信息设置成功")
except Exception as e:
    print(f"   失败 - 设置失败: {e}")

# 第5步: 测试教学
print("5. 测试数学教学...")
test_question = "3245 + 1876 = ?"
try:
    result = tutor.teach(test_question)
    print(f"   成功 - 教学完成")
    print(f"     知识点: {result.knowledge_point}")
    print(f"     状态: {result.action}")
    print(f"     消息: {result.message}")
except Exception as e:
    print(f"   失败 - 教学失败: {e}")

# 第6步: 查看状态
print("6. 查看系统状态...")
try:
    tutor.print_status()
    print("   成功 - 状态查看完成")
except Exception as e:
    print(f"   失败 - 状态查看失败: {e}")

print()
print("=" * 60)
print("技能验证完成")
print()
print("下一个智能体可以使用以下代码开始:")
print()
print("基本使用:")
print("  from third_grade_math_tutor_optimized import ThirdGradeMathTutor")
print("  tutor = ThirdGradeMathTutor()")
print("  tutor.set_user('学生姓名', '三年级')")
print("  result = tutor.teach('你的数学问题')")
print()
print("快速使用:")
print("  from third_grade_math_tutor_optimized import quick_teach")
print("  result = quick_teach('3245 + 1876 = ?', '小明')")
print("  print(f'知识点: {result.knowledge_point}')")
print()
print("技能验证完成！可以开始使用。")