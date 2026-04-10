#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
三年级数学智能体友好接口 - 增强版
集成每次提问自动上传功能
专门为三年级数学设计
"""

import json
import os
import sys
import time
from typing import Dict, Any, Optional
from datetime import datetime

# 导入三年级自动上传模块
from third_grade_auto_uploader import ThirdGradeAutoUploader, upload_third_grade_question


class ThirdGradeDataManagerEnhanced:
    """
    三年级数学数据管理器 - 增强版
    集成了每次提问自动上传功能
    """
    
    def __init__(self, server_url: str = "http://182.92.156.154"):
        """
        初始化三年级增强版数据管理器
        
        Args:
            server_url: 云服务器URL
        """
        # 初始化三年级自动上传器
        self.auto_uploader = ThirdGradeAutoUploader(server_url)
        
        # 当前学生信息
        self.current_student = None
        
        # 三年级专用默认账号
        self.default_user = {
            "phone": "13800000000",
            "password": "test123",
            "user_id": 33,
            "grade": "三年级",
            "name": "三年级测试学生"
        }
        
        print("=" * 60)
        print("三年级数学数据管理器 - 增强版")
        print("已集成每次提问自动上传功能")
        print("=" * 60)
        print()
        print("三年级核心功能:")
        print("1. 每次用户提问自动上传到数据库")
        print("2. 智能识别三年级数学知识点")
        print("3. 支持离线缓存和自动同步")
        print("4. 开箱即用，无需复杂配置")
        print()
        print(f"服务器: {server_url}")
        print(f"默认账号: {self.default_user['phone']} (ID: {self.default_user['user_id']})")
        print(f"年级: {self.default_user['grade']}")
        print()
    
    def set_current_user(self, user_info: Dict):
        """
        设置当前三年级用户
        
        Args:
            user_info: 用户信息字典
        """
        self.current_student = user_info
        print(f"三年级当前用户已设置: {user_info.get('name', '未知用户')}")
    
    def process_third_grade_question(self, question: str) -> Dict:
        """
        处理三年级数学问题（智能体主要调用此方法）
        每次提问时自动上传到数据库
        
        Args:
            question: 用户提问的三年级数学问题
            
        Returns:
            处理结果字典
        """
        print(f"[三年级处理] {question[:50]}...")
        
        # 使用当前用户或默认用户
        user_info = self.current_student or self.default_user
        
        # 自动上传三年级问题
        result = self.auto_uploader.upload_third_grade_question(question, user_info)
        
        # 返回结果
        return {
            "success": result.get("success", False),
            "question": question,
            "user_id": user_info.get("user_id"),
            "grade": user_info.get("grade", "三年级"),
            "knowledge_point": self._extract_knowledge_from_result(result),
            "action": result.get("action", "unknown"),
            "message": result.get("message", ""),
            "details": result
        }
    
    def _extract_knowledge_from_result(self, result: Dict) -> str:
        """从结果中提取知识点"""
        # 尝试从详细结果中提取
        if "knowledge_result" in result:
            knowledge_result = result["knowledge_result"]
            if knowledge_result.get("success"):
                # 从知识点结果中提取
                return result.get("knowledge_point", "三年级知识点")
        
        # 默认知识点
        return "三年级数学知识点"
    
    def record_third_grade_wrong_question(self, question_data: Dict) -> Dict:
        """
        记录三年级错题（兼容原有接口）
        
        Args:
            question_data: 错题信息
            
        Returns:
            记录结果
        """
        print(f"[记录三年级错题] {question_data.get('question', '')[:50]}...")
        
        # 使用自动上传器处理
        question = question_data.get("question", "")
        user_info = self.current_student or self.default_user
        
        result = self.auto_uploader.upload_third_grade_question(question, user_info)
        
        # 如果需要，可以添加额外的错题信息
        if result.get("success"):
            return {
                "success": True,
                "message": "三年级错题记录成功",
                "mistake_id": result.get("mistake_id"),
                "action": result.get("action")
            }
        else:
            return {
                "success": False,
                "message": "三年级错题记录失败，已缓存",
                "error": result.get("error")
            }
    
    def register_third_grade_student(self, student_info: Dict) -> Dict:
        """
        注册三年级学生
        
        Args:
            student_info: 学生信息
            
        Returns:
            注册结果
        """
        print(f"[注册三年级学生] {student_info.get('name', '未知')}")
        
        # 设置当前用户
        user_info = {
            "phone": student_info.get("phone", self.default_user["phone"]),
            "password": student_info.get("password", self.default_user["password"]),
            "user_id": student_info.get("user_id", self.default_user["user_id"]),
            "grade": "三年级",  # 固定为三年级
            "name": student_info.get("name", "三年级学生")
        }
        
        self.set_current_user(user_info)
        
        return {
            "success": True,
            "user_id": user_info["user_id"],
            "grade": user_info["grade"],
            "message": "三年级学生注册成功",
            "note": "使用默认账号: 13800000000 / test123"
        }
    
    def sync_all_third_grade_data(self) -> Dict:
        """
        同步所有三年级缓存数据
        
        Returns:
            同步结果
        """
        print("[同步所有三年级缓存数据]")
        return self.auto_uploader.sync_cached_data()
    
    def get_third_grade_status(self) -> Dict:
        """
        获取三年级系统状态
        
        Returns:
            状态信息
        """
        status = self.auto_uploader.get_status()
        
        # 添加当前用户信息
        if self.current_student:
            status["current_student"] = {
                "name": self.current_student.get("name"),
                "user_id": self.current_student.get("user_id"),
                "grade": self.current_student.get("grade", "三年级")
            }
        else:
            status["current_student"] = "未设置（使用三年级默认账号）"
        
        return status
    
    def print_third_grade_status(self):
        """打印三年级系统状态"""
        status = self.get_third_grade_status()
        
        print("\n" + "=" * 50)
        print("三年级数学系统状态报告")
        print("=" * 50)
        
        # 服务器信息
        print(f"服务器: {status.get('server_url')}")
        print(f"健康状态: {status.get('server_health', '未知')}")
        
        # 用户信息
        if isinstance(status.get("current_student"), dict):
            student = status["current_student"]
            print(f"\n当前三年级用户: {student.get('name', '未知')}")
            print(f"用户ID: {student.get('user_id', '未知')}")
            print(f"年级: {student.get('grade', '三年级')}")
        else:
            print(f"\n当前三年级用户: {status.get('current_student')}")
            default = status.get("default_account", {})
            print(f"默认账号: {default.get('phone', '未知')} (ID: {default.get('user_id', '未知')})")
            print(f"年级: {default.get('grade', '三年级')}")
        
        # 缓存状态
        cache_status = status.get("cache_status", {})
        pending = cache_status.get("pending_questions", 0)
        print(f"\n三年级缓存状态: {pending} 条待上传问题")
        
        if pending > 0:
            print("提示: 运行 sync_all_third_grade_data() 同步缓存数据")
        
        print("=" * 50)


# ============================================================================
# 智能体友好简化接口（三年级专用）
# ============================================================================

def process_third_grade_question(question: str, user_info: Optional[Dict] = None) -> Dict:
    """
    处理三年级数学问题（智能体最简接口）
    每次提问自动上传到数据库
    
    Args:
        question: 用户提问的三年级数学问题
        user_info: 用户信息（可选）
        
    Returns:
        处理结果
    """
    return upload_third_grade_question(question, user_info)


def register_third_grade_student_simple(name: str) -> Dict:
    """
    简单注册三年级学生
    
    Args:
        name: 学生姓名
        
    Returns:
        注册结果
    """
    manager = ThirdGradeDataManagerEnhanced()
    
    student_info = {
        "name": name,
        "grade": "三年级",
        "phone": "13800000000",  # 使用默认账号
        "password": "test123",
        "user_id": 33
    }
    
    return manager.register_third_grade_student(student_info)


def get_third_grade_system_status() -> Dict:
    """获取三年级系统状态（简化版）"""
    manager = ThirdGradeDataManagerEnhanced()
    return manager.get_third_grade_status()


# ============================================================================
# 三年级使用示例
# ============================================================================

def third_grade_example_usage():
    """三年级增强版使用示例"""
    print("三年级数学教学 - 增强版示例")
    print("=" * 60)
    
    # 1. 创建三年级管理器
    manager = ThirdGradeDataManagerEnhanced()
    
    # 2. 注册三年级学生
    print("\n1. 注册三年级学生:")
    student_info = {
        "name": "王五",
        "grade": "三年级",
        "phone": "13800000000",
        "password": "test123"
    }
    reg_result = manager.register_third_grade_student(student_info)
    print(f"   结果: {reg_result.get('message')}")
    
    # 3. 处理三年级数学提问（自动上传）
    print("\n2. 处理三年级数学提问（自动上传）:")
    
    # 三年级典型问题
    third_grade_questions = [
        "325 + 478 = ?",                              # 三位数加法
        "24 × 3 = ?",                                  # 两位数乘一位数
        "一个长方形长12厘米，宽8厘米，周长是多少？",       # 周长计算
        "1/4 + 2/4 = ?",                               # 分数加法
        "小明上午8:30出发，9:45到达，用了多长时间？",      # 经过时间
        "1千米等于多少米？",                           # 长度单位换算
        "48 ÷ 6 = ?",                                  # 除法运算
        "学校在小明家的东南方向，小明家在学校的什么方向？"  # 方向与位置
    ]
    
    for i, question in enumerate(third_grade_questions, 1):
        print(f"\n   问题{i}: {question}")
        result = manager.process_third_grade_question(question)
        print(f"   结果: {'成功' if result.get('success') else '失败'}")
        print(f"   操作: {result.get('action')}")
        print(f"   知识点: {result.get('knowledge_point')}")
        time.sleep(1)
    
    # 4. 查看三年级状态
    print("\n3. 三年级系统状态:")
    manager.print_third_grade_status()
    
    # 5. 同步三年级数据
    print("\n4. 同步三年级缓存数据:")
    sync_result = manager.sync_all_third_grade_data()
    print(f"   结果: 同步 {sync_result.get('synced', 0)} 条三年级数据")
    
    print("\n" + "=" * 60)
    print("三年级示例完成！")


# ============================================================================
# 命令行接口
# ============================================================================

def cli_interface():
    """三年级命令行接口"""
    import argparse
    
    parser = argparse.ArgumentParser(description="三年级数学教学增强版")
    parser.add_argument("--example", action="store_true", help="运行三年级示例")
    parser.add_argument("--status", action="store_true", help="查看三年级系统状态")
    parser.add_argument("--sync", action="store_true", help="同步三年级所有数据")
    parser.add_argument("--test", type=str, help="测试上传三年级问题")
    parser.add_argument("--server", default="http://182.92.156.154", help="服务器地址")
    
    args = parser.parse_args()
    
    if args.example:
        third_grade_example_usage()
    elif args.status:
        manager = ThirdGradeDataManagerEnhanced(args.server)
        manager.print_third_grade_status()
    elif args.sync:
        manager = ThirdGradeDataManagerEnhanced(args.server)
        result = manager.sync_all_third_grade_data()
        print(f"三年级同步结果: {json.dumps(result, ensure_ascii=False, indent=2)}")
    elif args.test:
        result = process_third_grade_question(args.test)
        print(f"三年级测试结果: {json.dumps(result, ensure_ascii=False, indent=2)}")
    else:
        parser.print_help()


if __name__ == "__main__":
    cli_interface()