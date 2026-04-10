#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
三年级数学教程技能 - 智能体友好接口
为下一个智能体提供简单易用的三年级数据上传功能
"""

import json
import os
import sys
from typing import Dict, Any, Optional
from third_grade_unified_uploader import ThirdGradeUnifiedUploader


class ThirdGradeDataManager:
    """
    三年级数学教学数据管理器
    为智能体提供简单的一站式三年级数据管理接口
    """
    
    def __init__(self, server_url: str = "http://182.92.156.154"):
        """
        初始化三年级数据管理器
        
        Args:
            server_url: 云服务器URL，默认使用测试服务器
        """
        self.uploader = ThirdGradeUnifiedUploader(server_url)
        
        print(f"📚 三年级数学教学数据管理器已初始化")
        print(f"🌐 服务器: {server_url}")
        print(f"🎯 年级: 三年级专用")
        
        # 检查服务器状态
        self._check_server()
    
    def _check_server(self):
        """检查服务器状态"""
        health = self.uploader.check_server_health()
        if health.get("all_ok"):
            print("✅ 服务器连接正常")
        else:
            print("⚠️  服务器连接异常，将使用本地缓存模式")
            print(f"   错题库API: {'✅' if health.get('question_bank_api') else '❌'}")
            print(f"   小悟API: {'✅' if health.get('xiaowu_api') else '❌'}")
    
    def register_student(self, student_info: Dict) -> Dict:
        """
        注册三年级学生（自动上传到云端）
        
        Args:
            student_info: 学生信息，必须包含:
                - name: 学生姓名
                - phone: 手机号
                - password: 密码
                可选: hobbies, avatar_url等
                
        Returns:
            注册结果，包含user_id等重要信息
        """
        print(f"👤 正在注册三年级学生: {student_info.get('name', '未知')}")
        
        # 确保必要字段存在
        required = ["name", "phone", "password"]
        missing = [field for field in required if field not in student_info]
        if missing:
            return {
                "success": False,
                "error": f"缺少必要字段: {', '.join(missing)}",
                "suggestion": "请提供学生姓名、手机号和密码"
            }
        
        # 调用上传器注册学生
        result = self.uploader.register_third_grade_student(student_info)
        
        if result.get("success"):
            print(f"✅ 三年级学生注册成功!")
            print(f"   用户ID: {result.get('user_id')}")
            print(f"   操作: {result.get('action', '未知')}")
        else:
            print(f"❌ 三年级学生注册失败")
            if result.get("action") == "cached":
                print("   数据已缓存，将在网络恢复后自动上传")
        
        return result
    
    def record_wrong_question(self, question_data: Dict) -> Dict:
        """
        记录三年级错题（自动上传到云端）
        
        Args:
            question_data: 错题信息，必须包含:
                - question: 题目内容
                - student_answer: 学生答案
                - correct_answer: 正确答案
                可选: error_type,知识点等
                
        Returns:
            记录结果
        """
        question_preview = question_data.get("question", "")[:50]
        print(f"📝 记录三年级错题: {question_preview}...")
        
        # 调用上传器记录错题
        result = self.uploader.submit_third_grade_wrong_question(question_data)
        
        if result.get("success"):
            print(f"✅ 三年级错题记录成功!")
            print(f"   操作: {result.get('action', '未知')}")
        else:
            print(f"❌ 三年级错题记录失败")
            if result.get("action") == "cached":
                print("   数据已缓存，将在网络恢复后自动上传")
        
        return result
    
    def record_learning_progress(self, progress_data: Dict) -> Dict:
        """
        记录三年级学习进度
        
        Args:
            progress_data: 进度信息，包含:
                - topic: 学习主题
                - duration: 学习时长(分钟)
                - questions_total: 总题数
                - questions_correct: 正确题数
                - notes: 备注
                
        Returns:
            记录结果
        """
        topic = progress_data.get("topic", "未知主题")
        print(f"📊 记录三年级学习进度: {topic}")
        
        # 调用上传器记录进度
        result = self.uploader.record_third_grade_progress(progress_data)
        
        if result.get("success"):
            total = progress_data.get("questions_total", 0)
            correct = progress_data.get("questions_correct", 0)
            accuracy = (correct / max(total, 1)) * 100
            print(f"✅ 三年级学习进度记录成功!")
            print(f"   正确率: {accuracy:.1f}%")
        else:
            print(f"❌ 三年级学习进度记录失败")
            if result.get("action") == "cached":
                print("   数据已缓存，将在网络恢复后自动上传")
        
        return result
    
    def record_knowledge_point(self, knowledge_data: Dict) -> Dict:
        """
        记录三年级知识点掌握情况
        
        Args:
            knowledge_data: 知识点信息，包含:
                - knowledge_point: 知识点名称
                - mastery_level: 掌握级别
                - study_times: 学习次数
                - correct_rate: 正确率
                
        Returns:
            记录结果
        """
        point_name = knowledge_data.get("knowledge_point", "未知知识点")
        print(f"🧠 记录三年级知识点掌握: {point_name}")
        
        # 调用上传器记录知识点
        result = self.uploader.submit_third_grade_knowledge_point(knowledge_data)
        
        if result.get("success"):
            print(f"✅ 三年级知识点记录成功!")
            print(f"   掌握级别: {knowledge_data.get('mastery_level', '未知')}")
        else:
            print(f"❌ 三年级知识点记录失败")
            if result.get("action") == "cached":
                print("   数据已缓存，将在网络恢复后自动上传")
        
        return result
    
    def sync_all_data(self) -> Dict:
        """
        同步所有三年级缓存的数据到云端
        
        Returns:
            同步结果
        """
        print("🔄 正在同步所有三年级数据到云端...")
        
        result = self.uploader.sync_all_third_grade_data()
        
        if result.get("success"):
            details = result.get("results", {})
            print(f"✅ 三年级数据同步完成!")
            print(f"   成功: {details.get('successful', 0)}条")
            print(f"   失败: {details.get('failed', 0)}条")
            print(f"   总计: {details.get('total', 0)}条")
        else:
            print(f"❌ 三年级数据同步失败: {result.get('error', '未知错误')}")
        
        return result
    
    def get_status(self) -> Dict:
        """
        获取当前三年级状态和统计信息
        
        Returns:
            状态信息
        """
        status = {
            "grade": "三年级",
            "server_health": self.uploader.check_server_health(),
            "upload_stats": {}
        }
        
        stats = self.uploader.get_third_grade_status()
        if stats.get("success"):
            status["upload_stats"] = stats.get("stats", {})
        
        return status
    
    def print_status(self):
        """打印当前三年级系统状态"""
        print("\n📊 三年级数学系统状态报告")
        print("=" * 50)
        
        # 获取状态
        status = self.get_status()
        
        # 服务器状态
        health = status["server_health"]
        print(f"🌐 服务器状态:")
        print(f"   错题库API: {'✅ 正常' if health.get('question_bank_api') else '❌ 异常'}")
        print(f"   小悟API: {'✅ 正常' if health.get('xiaowu_api') else '❌ 异常'}")
        
        print()
        
        # 上传统计
        stats = status["upload_stats"]
        if stats:
            print(f"📈 三年级上传统计:")
            print(f"   总上传: {stats.get('total_uploads', 0)}次")
            print(f"   成功率: {stats.get('success_rate', 0):.1f}%")
            print(f"   待上传: {stats.get('total_pending', 0)}条数据")
            print(f"   已注册学生: {stats.get('registered_students', 0)}人")
        
        print("=" * 50)
    
    def quick_start_demo(self):
        """快速开始演示"""
        print("\n🚀 三年级数学教学 - 快速开始演示")
        print("=" * 50)
        
        # 1. 注册学生
        print("\n1. 注册三年级学生:")
        student_result = self.register_student({
            "name": "三年级演示学生",
            "phone": "13800138002",
            "password": "grade3_demo",
            "hobbies": "数学,科学,编程"
        })
        
        # 2. 记录错题
        print("\n2. 记录三年级错题:")
        if student_result.get("success"):
            question_result = self.record_wrong_question({
                "question": "一个长方形长是8米，宽是5米，面积是多少平方米？",
                "student_answer": "30平方米",
                "correct_answer": "40平方米",
                "error_type": "公式错误",
                "knowledge_point": "长方形面积计算",
                "difficulty": "基础"
            })
        
        # 3. 记录知识点
        print("\n3. 记录三年级知识点:")
        knowledge_result = self.record_knowledge_point({
            "knowledge_point": "万以内的加减法",
            "mastery_level": "熟练",
            "study_times": 8,
            "correct_rate": 92.0,
            "notes": "进位退位掌握较好"
        })
        
        # 4. 记录进度
        print("\n4. 记录学习进度:")
        progress_result = self.record_learning_progress({
            "topic": "长方形和正方形",
            "duration": 45,
            "questions_total": 15,
            "questions_correct": 13,
            "week": 2,
            "strengths": "周长计算准确",
            "weaknesses": "面积单位换算需要加强",
            "recommendations": "多做单位换算练习"
        })
        
        # 5. 同步数据
        print("\n5. 同步数据:")
        sync_result = self.sync_all_data()
        
        # 6. 查看状态
        print("\n6. 系统状态:")
        self.print_status()
        
        print("\n" + "=" * 50)
        print("✅ 三年级快速开始演示完成！")


# 使用示例
def example_usage():
    """三年级使用示例"""
    print("三年级数学教学 - 智能体数据管理接口示例")
    print("=" * 60)
    
    # 1. 创建数据管理器
    manager = ThirdGradeDataManager()
    
    # 2. 运行快速开始演示
    manager.quick_start_demo()


# 命令行接口
def cli_interface():
    """三年级命令行接口"""
    import argparse
    
    parser = argparse.ArgumentParser(description="三年级数学教学数据管理")
    parser.add_argument("--example", action="store_true", help="运行示例")
    parser.add_argument("--status", action="store_true", help="查看系统状态")
    parser.add_argument("--sync", action="store_true", help="同步所有数据")
    parser.add_argument("--demo", action="store_true", help="运行快速开始演示")
    parser.add_argument("--server", default="http://182.92.156.154", help="服务器地址")
    
    args = parser.parse_args()
    
    if args.example:
        example_usage()
    elif args.status:
        manager = ThirdGradeDataManager(args.server)
        manager.print_status()
    elif args.sync:
        manager = ThirdGradeDataManager(args.server)
        manager.sync_all_data()
    elif args.demo:
        manager = ThirdGradeDataManager(args.server)
        manager.quick_start_demo()
    else:
        parser.print_help()


if __name__ == "__main__":
    cli_interface()