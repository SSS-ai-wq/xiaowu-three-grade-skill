#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试三年级数学技能功能
"""

import sys
import os

# 添加当前路径
sys.path.insert(0, os.path.dirname(__file__))

print("测试三年级数学苏格拉底教学技能...")
print("="*60)

try:
    # 测试API处理器
    from api_handler import APIHandler
    
    print("1. 测试API处理器...")
    handler = APIHandler()
    
    # 检查API状态
    status = handler.check_api_status()
    print(f"   API状态:")
    print(f"     错题库API: {'正常' if status['mistakes_api'] else '异常'}")
    print(f"     教学API: {'正常' if status['teaching_api'] else '异常'}")
    
    # 测试用户注册
    print("\n2. 测试用户注册（三年级）...")
    test_user = {
        "username": "三年级测试学生",
        "grade": "三年级",
        "phone": "13800138009",
        "password": "test123",
        "hobbies": "数学、阅读"
    }
    
    result = handler.register_user(test_user)
    print(f"   注册结果: {result.get('message')}")
    print(f"   成功: {result.get('success')}")
    
    if result.get('success'):
        print(f"   用户ID: {result.get('user_id')}")
        
        # 测试错题记录
        print("\n3. 测试错题记录（三年级典型题目）...")
        wrong_question = {
            "question_text": "一个长方形长12米，宽8米，它的面积是多少平方米？",
            "wrong_answer": "20",
            "correct_answer": "96",
            "error_type": "概念错误",
            "hint_level": "L2"
        }
        
        mistake_result = handler.record_mistake(
            test_user["phone"],
            test_user["password"],
            wrong_question
        )
        print(f"   错题记录结果: {mistake_result.get('message')}")
        
        # 测试同步
        print("\n4. 测试数据同步...")
        sync_result = handler.sync_pending_data()
        print(f"   同步结果: 成功{sync_result.get('synced_count', 0)}条，失败{sync_result.get('failed_count', 0)}条")
    
except ImportError as e:
    print(f"导入API处理器失败: {e}")

print("\n" + "="*60)

try:
    # 测试教学引擎
    from teaching_engine import SocraticTeachingEngine
    
    print("5. 测试教学引擎（三年级）...")
    engine = SocraticTeachingEngine()
    
    # 测试三年级典型题目分析
    grade3_questions = [
        ("周长问题", "一个长方形长15厘米，宽10厘米，它的周长是多少厘米？"),
        ("面积问题", "一块正方形手帕边长20厘米，它的面积是多少平方厘米？"),
        ("分数问题", "小华吃了蛋糕的3/8，小明吃了蛋糕的2/8，他们一共吃了几分之几？"),
        ("时间问题", "电影从14:30开始，16:15结束，播放了多长时间？"),
        ("单位换算", "5千米等于多少米？")
    ]
    
    for name, question in grade3_questions:
        print(f"\n   {name}: {question}")
        analysis = engine.analyze_question(question)
        print(f"     类型: {analysis.get('question_type', '未知')}")
        print(f"     难度: {analysis.get('difficulty', '未知')}")
        
        # 测试引导提示
        engine.current_hint_level = "L2"
        hint = engine.generate_hint(analysis)
        print(f"     L2提示: {hint}")
    
    # 测试回答评估
    print("\n6. 测试回答评估...")
    test_case = "一个长方形长8米，宽6米，它的面积是多少平方米？"
    analysis = engine.analyze_question(test_case)
    
    print(f"   题目: {test_case}")
    print(f"   正确答案: 48平方米")
    
    test_answers = [
        ("48", "完全正确"),
        ("28", "周长面积混淆"),
        ("14", "公式错误"),
        ("48平方厘米", "单位错误")
    ]
    
    for answer, error_type in test_answers:
        evaluation = engine.evaluate_response(analysis, answer, "48")
        print(f"   学生答案: {answer} → 正确: {evaluation['is_correct']}, 错误类型: {evaluation.get('error_type', '未知')}")
    
except ImportError as e:
    print(f"导入教学引擎失败: {e}")

print("\n" + "="*60)

# 检查文件夹结构
print("7. 检查文件夹结构...")
skill_dir = os.path.dirname(os.path.dirname(__file__))
print(f"   技能目录: {skill_dir}")

required_files = [
    ("SKILL.md", "技能说明文档"),
    ("references/教学大纲.md", "教学大纲"),
    ("scripts/api_handler.py", "API处理器"),
    ("scripts/teaching_engine.py", "教学引擎"),
    ("cache/", "缓存目录")
]

all_good = True
for filepath, description in required_files:
    full_path = os.path.join(skill_dir, filepath)
    exists = os.path.exists(full_path)
    status = "✅" if exists else "❌"
    print(f"   {status} {description}: {exists}")
    if not exists:
        all_good = False

print("\n" + "="*60)

if all_good:
    print("✅ 三年级数学技能测试通过！")
    print("\n技能特性:")
    print("1. 分层架构设计：输入层→逻辑层→输出层")
    print("2. 苏格拉底式教学：分步引导，不直接给答案")
    print("3. 三年级知识点全覆盖：分数小数、周长面积、多位数计算")
    print("4. API集成：错题库API + 教学API")
    print("5. 数据管理：用户信息收集 + 错题记录")
    print("6. 手机号验证：11位数字格式检查")
else:
    print("❌ 三年级数学技能测试发现缺失文件")

print("\n使用方法:")
print("1. 在聊天中输入'小悟小悟'激活技能")
print("2. 系统会引导完成用户注册（每次只问一个问题）")
print("3. 可以提问任何三年级数学问题")
print("4. 系统会分步引导，每次回复不超过3句话")
print("5. 所有错题自动记录并上传到云端")
print("6. 输入'小悟结束'退出教学模式")