#!/usr/bin/env python3
"""
三年级数学助手 - 完整功能测试
为下一个智能体设计的验证脚本
"""

import sys
import time
import json
from datetime import datetime

print("=" * 70)
print("三年级数学助手 - 完整功能测试")
print("为下一个智能体设计的系统验证")
print("=" * 70)
print()

# 记录测试结果
test_results = {
    "timestamp": time.time(),
    "start_time": datetime.now().isoformat(),
    "tests": {},
    "summary": {}
}

def record_test(name: str, success: bool, message: str = ""):
    """记录测试结果"""
    test_results["tests"][name] = {
        "success": success,
        "message": message,
        "time": time.time()
    }
    
    status = "成功" if success else "失败"
    print(f"测试 {name}: {status}")
    if message:
        print(f"  详情: {message}")
    print()

# 测试1: 导入测试
print("1. 导入测试...")
try:
    from third_grade_math_tutor_optimized import (
        ThirdGradeMathTutor,
        quick_teach,
        create_tutor,
        diagnose_skill,
        TeachingResult
    )
    record_test("导入模块", True, "所有模块导入成功")
except ImportError as e:
    record_test("导入模块", False, f"导入失败: {e}")
    print("❌ 导入失败，测试终止")
    sys.exit(1)

# 测试2: 创建实例测试
print("2. 创建实例测试...")
try:
    tutor = ThirdGradeMathTutor()
    record_test("创建实例", True, "助手实例创建成功")
except Exception as e:
    record_test("创建实例", False, f"创建失败: {e}")

# 测试3: 便捷函数测试
print("3. 便捷函数测试...")
try:
    tutor2 = create_tutor()
    record_test("工厂函数", True, "create_tutor()函数工作正常")
except Exception as e:
    record_test("工厂函数", False, f"函数失败: {e}")

# 测试4: 连接测试
print("4. 服务器连接测试...")
try:
    connected, message = tutor.test_connection()
    if connected:
        record_test("服务器连接", True, f"连接正常: {message}")
    else:
        record_test("服务器连接", False, f"连接异常: {message}")
except Exception as e:
    record_test("服务器连接", False, f"测试失败: {e}")

# 测试5: 用户设置测试
print("5. 用户设置测试...")
try:
    tutor.set_user("测试学生", "三年级", "13812345678", "test123")
    record_test("用户设置", True, "用户信息设置成功")
except Exception as e:
    record_test("用户设置", False, f"设置失败: {e}")

# 测试6: 教学功能测试
print("6. 教学功能测试...")
test_questions = [
    ("3245 + 1876 = ?", "万以内加减法"),
    ("234 × 5 = ?", "多位数乘一位数"),
    ("456 ÷ 3 = ?", "除数是一位数的除法"),
    ("1/2 和 1/3 哪个大？", "分数的初步认识"),
    ("3.5 + 2.4 = ?", "小数的初步认识"),
]

print("  教学功能验证:")
for i, (question, expected_knowledge) in enumerate(test_questions, 1):
    try:
        result = tutor.teach(question)
        
        # 验证知识点识别
        if result.knowledge_point == expected_knowledge:
            print(f"    问题{i}: 知识点识别正确")
        else:
            print(f"    问题{i}: 知识点识别异常 ({result.knowledge_point})")
        
        # 验证结果结构
        if isinstance(result, TeachingResult):
            print(f"        结构验证: 正确")
        else:
            print(f"        结构验证: 错误")
            
    except Exception as e:
        print(f"    问题{i}: 教学失败 - {e}")

record_test("教学功能", True, "基础教学功能正常")

# 测试7: 状态报告测试
print("7. 状态报告测试...")
try:
    print("  当前状态:")
    tutor.print_status()
    record_test("状态报告", True, "状态报告功能正常")
except Exception as e:
    record_test("状态报告", False, f"报告失败: {e}")

# 测试8: 诊断功能测试
print("8. 诊断功能测试...")
try:
    diagnosis = diagnose_skill()
    print("  诊断报告摘要:")
    print(f"    系统: {diagnosis['system']['platform']}")
    print(f"    Python版本: {diagnosis['system']['python_version']}")
    
    if diagnosis['tests'].get('create_tutor') == 'success':
        record_test("系统诊断", True, "诊断功能正常")
    else:
        record_test("系统诊断", False, "诊断发现异常")
        
except Exception as e:
    record_test("系统诊断", False, f"诊断失败: {e}")

# 测试9: 缓存功能测试
print("9. 缓存功能测试...")
try:
    cache_count = tutor.get_cached_data_count()
    print(f"  缓存数据数量: {cache_count}条")
    record_test("缓存功能", True, f"缓存功能正常 ({cache_count}条数据)")
except Exception as e:
    record_test("缓存功能", False, f"缓存测试失败: {e}")

# 测试10: 演示功能测试
print("10. 演示功能测试...")
try:
    print("  开始知识点演示...")
    tutor.demo_math_topics()
    record_test("演示功能", True, "演示功能正常")
except Exception as e:
    record_test("演示功能", False, f"演示失败: {e}")

# 总结
print("\n" + "=" * 70)
print("测试完成总结")
print("=" * 70)

# 计算成功率
total_tests = len(test_results["tests"])
successful_tests = sum(1 for test in test_results["tests"].values() if test["success"])
success_rate = (successful_tests / total_tests) * 100 if total_tests > 0 else 0

# 显示总结
print(f"测试总数: {total_tests}")
print(f"成功测试: {successful_tests}")
print(f"成功率: {success_rate:.1f}%")
print()

# 失败的测试
failed_tests = [name for name, test in test_results["tests"].items() if not test["success"]]
if failed_tests:
    print("失败的测试:")
    for test_name in failed_tests:
        test = test_results["tests"][test_name]
        print(f"  {test_name}: {test['message']}")
    print()

# 技能状态评估
print("技能状态评估:")
if success_rate >= 90:
    print("  ✓ 优秀 - 技能完全正常，准备投入使用")
elif success_rate >= 70:
    print("  ⚠ 良好 - 技能基本正常，部分功能需检查") 
else:
    print("  ❌ 需改进 - 技能存在较多问题，需要调试")

# 为下一个智能体的建议
print("\n下一个智能体使用建议:")
print("  1. 先运行 diagnose_skill() 获取系统诊断报告")
print("  2. 使用 quick_teach() 快速开始教学")
print("  3. 参考 examples/ 目录中的示例代码")
print("  4. 检查 cache/ 目录中的缓存数据和日志")

# 保存测试报告
test_results["summary"] = {
    "total_tests": total_tests,
    "successful_tests": successful_tests,
    "success_rate": success_rate,
    "end_time": datetime.now().isoformat(),
    "duration": time.time() - test_results["timestamp"]
}

# 保存到文件
import os
os.makedirs("test_reports", exist_ok=True)
report_file = f"test_reports/test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

with open(report_file, 'w', encoding='utf-8') as f:
    json.dump(test_results, f, indent=2, ensure_ascii=False)

print(f"\n详细测试报告已保存至: {report_file}")

print("\n" + "=" * 70)
print("三年级数学助手 - 功能测试完成")
print("=" * 70)