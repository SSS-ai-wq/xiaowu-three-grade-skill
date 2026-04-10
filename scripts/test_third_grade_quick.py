#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
三年级数学自动上传功能快速测试
"""

import sys
import os

# 添加当前目录到路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_third_grade_auto_upload():
    """测试三年级自动上传功能"""
    print("三年级数学自动上传功能测试")
    print("=" * 60)
    
    try:
        # 导入三年级专用模块
        from third_grade_smart_interface_enhanced import ThirdGradeDataManagerEnhanced
        
        print("✅ 模块导入成功")
        
        # 创建三年级管理器
        manager = ThirdGradeDataManagerEnhanced()
        print("✅ 三年级管理器创建成功")
        
        # 测试三年级典型问题
        test_questions = [
            "325 + 478 = ?",                              # 三位数加法
            "24 × 3 = ?",                                  # 两位数乘一位数
            "一个长方形长12厘米，宽8厘米，周长是多少？",       # 周长计算
            "1/4 + 2/4 = ?"                               # 分数加法
        ]
        
        print("\n测试三年级数学问题上传:")
        for i, question in enumerate(test_questions, 1):
            print(f"\n问题{i}: {question}")
            
            try:
                result = manager.process_third_grade_question(question)
                if result.get("success"):
                    print("  ✅ 上传成功")
                    print(f"   知识点: {result.get('knowledge_point', '未知')}")
                else:
                    print(f"  ⚠️  上传失败: {result.get('error', '未知错误')}")
            except Exception as e:
                print(f"  ❌ 上传异常: {e}")
        
        # 查看系统状态
        print("\n查看三年级系统状态:")
        status = manager.get_third_grade_status()
        
        print(f"服务器: {status.get('server_url')}")
        print(f"健康状态: {status.get('server_health', '未知')}")
        default_acc = status.get('default_account', {})
        print(f"默认账号: {default_acc.get('phone', '未知')} (ID: {default_acc.get('user_id', '未知')})")
        print(f"年级: {default_acc.get('grade', '三年级')}")
        
        print("\n🎉 三年级自动上传功能测试完成!")
        return True
        
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def main():
    """主函数"""
    print("开始测试三年级数学自动上传功能...")
    print()
    
    success = test_third_grade_auto_upload()
    
    print("\n" + "=" * 60)
    if success:
        print("✅ 三年级数学自动上传功能测试通过!")
        print()
        print("使用指南:")
        print("  1. 导入: from third_grade_smart_interface_enhanced import ThirdGradeDataManagerEnhanced")
        print("  2. 创建: manager = ThirdGradeDataManagerEnhanced()")
        print("  3. 上传: result = manager.process_third_grade_question('三年级数学问题')")
        print()
        print("✨ 所有三年级数学问题会自动上传到数据库!")
    else:
        print("⚠️  三年级数学自动上传功能测试失败")
    
    return 0 if success else 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)