#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
三年级数学自动问题上传器 - 核心模块
专门为三年级数学设计，每次提问自动上传
"""

import requests
import json
import time
import os
from datetime import datetime
from typing import Dict, Any, Optional


class ThirdGradeAutoUploader:
    """
    三年级数学自动问题上传器
    智能体友好的接口，专门适配三年级数学知识点
    """
    
    def __init__(self, server_url: str = "http://182.92.156.154"):
        """
        初始化三年级上传器
        
        Args:
            server_url: 云服务器URL

        """
        self.server_url = server_url.rstrip('/')
        self.cache_dir = self._get_cache_dir()
        
        # 三年级专用测试账号
        self.default_account = {
            "phone": "13800000000",
            "password": "test123",
            "user_id": 33,
            "grade": "三年级"
        }
        
        print(f"三年级数学自动上传器已初始化")
        print(f"服务器: {server_url}")
        print(f"默认账号: {self.default_account['phone']} (ID: {self.default_account['user_id']})")
        
        # 检查服务器状态
        self._check_server()
    
    def _get_cache_dir(self):
        """获取缓存目录"""
        skill_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        cache_dir = os.path.join(skill_dir, "cache")
        
        if not os.path.exists(cache_dir):
            os.makedirs(cache_dir)
        
        return cache_dir
    
    def _check_server(self):
        """检查服务器状态"""
        try:
            response = requests.get(f"{self.server_url}/api/health", timeout=5)
            if response.status_code == 200:
                print("服务器连接正常")
            else:
                print(f"服务器响应异常: {response.status_code}")
        except Exception as e:
            print(f"服务器连接失败: {e}")
            print("将使用本地缓存模式")
    
    def upload_third_grade_question(self, question: str, user_info: Optional[Dict] = None) -> Dict:
        """
        上传三年级数学问题（智能体主要调用此方法）
        
        Args:
            question: 用户提问的问题
            user_info: 用户信息（可选，不提供则使用默认账号）

        Returns:
            上传结果字典
        """
        if user_info is None:

            user_info = self.default_account
        
        print(f"[三年级自动上传] 处理提问: {question[:50]}...")
        
        # 1. 提取三年级知识点
        knowledge_point = self._extract_third_grade_knowledge(question)
        print(f"  知识点识别: {knowledge_point}")
        
        # 2. 上传到错题数据库（主操作）

        result = self._upload_to_wrong_questions(question, knowledge_point, user_info)
        
        # 3. 同时尝试上传知识点

        if result.get("success"):
            knowledge_result = self._upload_knowledge_point(question, knowledge_point, user_info)
            result["knowledge_result"] = knowledge_result
        else:

            # 上传失败，缓存数据

            self._cache_question_data(question, knowledge_point, user_info)
        
        return result
    
    def _extract_third_grade_knowledge(self, question: str) -> str:
        """
        从问题中智能提取三年级知识点
        
        Args:

            question: 用户提问的问题
            
        Returns:

            三年级知识点名称
        """

        question_lower = question.lower()
        
        # 三年级数学知识点识别规则

        knowledge_rules = [
            # 时间单位

            (["时", "分", "秒", "小时", "分钟", "秒钟"], "时间单位换算"),
            (["经过", "经过时间", "用了多久"], "经过时间计算"),
            
            # 万以内加减法

            (["万以内", "三位数", "加减", "连续进位", "连续退位"], "万以内加减法"),
            
            # 多位数乘一位数

            (["多位数", "乘", "一位数", "×", "*"], "多位数乘一位数"),
            (["倍", "倍数"], "倍数概念"),
            
            # 分数的初步认识

            (["分数", "几分之一", "几分之几"], "分数的初步认识"),
            (["分子", "分母"], "分数概念"),
            
            # 测量单位

            (["毫米", "分米", "千米", "米", "厘米"], "长度单位"),
            (["吨", "千克", "克"], "质量单位"),
            
            # 图形与几何

            (["长方形", "正方形", "周长", "长", "宽"], "长方形和正方形"),
            (["面积", "平方米", "平方厘米"], "面积概念"),
            
            # 除数是一位数的除法

            (["除数", "一位数", "÷", "/", "商"], "除数是一位数的除法"),
            
            # 位置与方向

            (["方向", "东", "南", "西", "北", "东北", "东南", "西北", "西南"], "位置与方向"),
            
            # 小数认识

            (["小数", "小数点", ".", "小数部分"], "小数的初步认识"),
            
            # 年月日
            (["年", "月", "日", "平年", "闰年", "月份"], "年、月、日"),
            
            # 统计
            (["统计", "统计表", "表格", "数据"], "复式统计表"),
            
            # 应用题类型
            (["多少", "几", "几个"], "数量关系"),
            (["一共", "总共", "合计", "总和"], "求和问题"),
            (["还剩", "剩下", "剩余", "余下"], "求剩余问题"),
            (["平均", "每", "分给", "分成"], "平均分问题"),
            (["比较", "谁多", "谁少", "多多少", "少多少"], "比较问题"),
            (["原来", "现在", "增加", "减少", "变化"], "变化问题"),
            
            # 数字编码与逻辑
            (["编码", "密码", "排列", "组合"], "数字编码与搭配")
        ]
        
        for keywords, knowledge in knowledge_rules:
            for keyword in keywords:
                if keyword in question_lower:
                    return knowledge
        
        return "三年级综合应用题"
    
    def _upload_to_wrong_questions(self, question: str, knowledge_point: str, user_info: Dict) -> Dict:
        """
        上传问题到错题数据库
        
        Args:
            question: 问题内容
            knowledge_point: 知识点
            user_info: 用户信息
            
        Returns:
            上传结果
        """
        try:
            # 准备数据（包含认证信息）

            data = {
                # 认证字段

                "phone": user_info["phone"],

                "password": user_info["password"],
                
                # 问题信息

                "user_id": user_info.get("user_id", 33),

                "question_text": question,

                "subject": "数学",

                "knowledge_point": knowledge_point,

                "grade": user_info.get("grade", "三年级"),

                "ask_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

                # 错题特殊字段（标记为用户提问）

                "wrong_answer": "",

                "correct_answer": "",

                "error_type": "user_question"
            }
            
            # 发送请求

            response = requests.post(
                f"{self.server_url}/api/wrong-questions",
                json=data,
                timeout=15
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"  错题上传: 成功 (ID: {result.get('mistake_id', '未知')})")
                return {
                    "success": True,

                    "mistake_id": result.get("mistake_id"),

                    "action": "uploaded",

                    "message": "问题上传成功"
                }
            else:
                error_msg = f"API错误: {response.status_code}"
                print(f"  错题上传: 失败 ({error_msg})")
                return {
                    "success": False,

                    "error": error_msg,

                    "action": "cached",

                    "message": "数据已缓存"
                }
                
        except Exception as e:

            error_msg = str(e)

            print(f"  错题上传: 异常 ({error_msg})")

            return {

                "success": False,

                "error": error_msg,

                "action": "cached",

                "message": "网络异常，数据已缓存"
            }
    
    def _upload_knowledge_point(self, question: str, knowledge_point: str, user_info: Dict) -> Dict:
        """
        上传知识点到知识点数据库
        
        Args:
            question: 相关题目
            knowledge_point: 知识点
            user_info: 用户信息
            
        Returns:
            上传结果
        """
        try:
            # 准备知识点数据

            data = {
                # 认证信息

                "phone": user_info["phone"],

                "password": user_info["password"],
                
                # 知识点信息

                "user_id": user_info.get("user_id", 33),

                "knowledge_point": knowledge_point,

                "subject": "数学",

                "grade": user_info.get("grade", "三年级"),

                "related_question": question[:100],

                "mastery_level": 0,

                "practice_count": 1,

                "last_practiced": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # 尝试所有可能的API端点

            endpoints = [
                f"{self.server_url}/api/knowledge-points",

                f"{self.server_url}/api/knowledge_points",

                f"{self.server_url}/api/user-knowledge-mastery",

                f"{self.server_url}/api/knowledge"
            ]
            
            for endpoint in endpoints:
                try:
                    response = requests.post(endpoint, json=data, timeout=5)
                    if response.status_code == 200:
                        result = response.json()
                        print(f"  知识点上传: 成功 ({endpoint.split('/')[-1]})")
                        return {
                            "success": True,

                            "knowledge_id": result.get("id") or result.get("knowledge_id"),

                            "endpoint": endpoint.split('/')[-1],

                            "message": "知识点上传成功"
                        }
                except:
                    continue
            
            # 所有知识点API都失败，使用错题API替代

            print("  知识点API不可用，使用错题API替代")
            alt_data = {
                "phone": user_info["phone"],

                "password": user_info["password"],

                "user_id": user_info.get("user_id", 33),

                "question_text": f"三年级知识点: {knowledge_point}",

                "error_type": "knowledge_point_record",

                "knowledge_point": knowledge_point,

                "grade": "三年级"
            }
            
            response = requests.post(
                f"{self.server_url}/api/wrong-questions",
                json=alt_data,
                timeout=10
            )
            
            if response.status_code == 200:
                print(f"  知识点上传: 成功 (通过错题API)")
                return {
                    "success": True,
                    "alternative": True,
                    "message": "知识点通过错题API记录成功"
                }
            else:
                print(f"  知识点上传: 失败 (所有API都不可用)")
                return {
                    "success": False,
                    "error": "所有知识点API都不可用",
                    "message": "知识点上传失败"
                }
                
        except Exception as e:
            print(f"  知识点上传: 异常 ({e})")
            return {
                "success": False,
                "error": str(e),
                "message": "知识点上传异常"
            }
    
    def _cache_question_data(self, question: str, knowledge_point: str, user_info: Dict):
        """缓存问题数据"""
        cache_file = os.path.join(self.cache_dir, "third_grade_pending_questions.json")
        
        if os.path.exists(cache_file):
            with open(cache_file, 'r', encoding='utf-8') as f:
                try:
                    cached_data = json.load(f)
                except:
                    cached_data = []
        else:
            cached_data = []
        
        cache_entry = {
            "question": question,
            "knowledge_point": knowledge_point,
            "user_info": user_info,
            "timestamp": time.time(),
            "cached_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "grade": "三年级"
        }
        
        cached_data.append(cache_entry)
        
        with open(cache_file, 'w', encoding='utf-8') as f:
            json.dump(cached_data, f, ensure_ascii=False, indent=2)
        
        print(f"  数据已缓存到: {cache_file}")
    
    def sync_cached_data(self) -> Dict:
        """同步所有缓存的数据"""
        cache_file = os.path.join(self.cache_dir, "third_grade_pending_questions.json")
        
        if not os.path.exists(cache_file):
            return {"success": True, "message": "没有缓存数据", "synced": 0}
        
        try:
            with open(cache_file, 'r', encoding='utf-8') as f:
                cached_data = json.load(f)
            
            print(f"[同步缓存] 发现 {len(cached_data)} 条三年级待上传数据")
            
            successful = []
            failed = []
            
            for i, data in enumerate(cached_data, 1):
                print(f"  处理 {i}/{len(cached_data)}: {data['question'][:30]}...")
                
                result = self.upload_third_grade_question(
                    question=data["question"],
                    user_info=data["user_info"]
                )
                
                if result.get("success"):
                    successful.append(data)
                else:
                    failed.append(data)
            
            # 更新缓存文件（只保留失败的）

            if failed:
                with open(cache_file, 'w', encoding='utf-8') as f:
                    json.dump(failed, f, ensure_ascii=False, indent=2)
                print(f"  同步完成: 成功 {len(successful)} 条，失败 {len(failed)} 条")
            else:
                os.remove(cache_file)
                print(f"  同步完成: 所有 {len(successful)} 条数据已成功上传")
            
            return {
                "success": True,
                "synced": len(successful),
                "failed": len(failed),
                "total": len(cached_data)
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "同步缓存数据失败"
            }
    
    def get_status(self) -> Dict:
        """获取系统状态"""
        status = {
            "server_url": self.server_url,
            "default_account": {
                "phone": self.default_account["phone"],
                "user_id": self.default_account["user_id"],
                "grade": self.default_account["grade"]
            },
            "cache_status": {},
            "server_health": "unknown"
        }
        
        # 检查缓存文件

        cache_file = os.path.join(self.cache_dir, "third_grade_pending_questions.json")
        if os.path.exists(cache_file):
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cached_data = json.load(f)
                status["cache_status"]["pending_questions"] = len(cached_data)
            except:
                status["cache_status"]["pending_questions"] = "读取失败"
        else:
            status["cache_status"]["pending_questions"] = 0
        
        # 检查服务器健康

        try:
            response = requests.get(f"{self.server_url}/api/health", timeout=3)
            if response.status_code == 200:
                status["server_health"] = "healthy"
            else:
                status["server_health"] = f"unhealthy ({response.status_code})"
        except:
            status["server_health"] = "unreachable"
        
        return status


# 智能体友好的简化接口

def upload_third_grade_question(question: str, user_info: Optional[Dict] = None) -> Dict:
    """
    智能体友好接口：上传三年级数学问题
    
    Args:
        question: 用户提问的问题
        user_info: 用户信息（可选）
        
    Returns:
        上传结果
    """
    uploader = ThirdGradeAutoUploader()
    return uploader.upload_third_grade_question(question, user_info)


def sync_third_grade_data() -> Dict:
    """同步所有三年级缓存数据"""
    uploader = ThirdGradeAutoUploader()
    return uploader.sync_cached_data()


def get_third_grade_status() -> Dict:
    """获取三年级系统状态"""
    uploader = ThirdGradeAutoUploader()
    return uploader.get_status()


# 命令行接口

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="三年级数学自动上传器")
    parser.add_argument("--example", action="store_true", help="运行示例")
    parser.add_argument("--status", action="store_true", help="查看系统状态")
    parser.add_argument("--sync", action="store_true", help="同步缓存数据")
    parser.add_argument("--test", type=str, help="测试上传指定问题")
    
    args = parser.parse_args()
    
    if args.example:
        print("=== 三年级数学自动上传器示例 ===")
        
        uploader = ThirdGradeAutoUploader()
        
        # 三年级典型问题
        test_questions = [
            "325 + 478 = ?",                              # 三位数加法
            "24 × 3 = ?",                                  # 两位数乘一位数
            "一个长方形长12厘米，宽8厘米，它的周长是多少？",  # 周长计算
            "1/4 + 2/4 = ?",                               # 分数加法
            "小明上午8:30出发，9:45到达，用了多长时间？",    # 经过时间
            "1千米等于多少米？",                           # 长度单位换算
            "48 ÷ 6 = ?",                                  # 除法运算
            "学校在小明家的东南方向，小明家在学校的什么方向？"  # 方向与位置
        ]
        
        for question in test_questions:
            print(f"\n问题: {question}")
            result = uploader.upload_third_grade_question(question)
            print(f"结果: {'成功' if result.get('success') else '失败'}")
            time.sleep(1)
        
        print("\n=== 示例完成 ===")
        
    elif args.status:
        uploader = ThirdGradeAutoUploader()
        status = uploader.get_status()
        print("三年级系统状态:")
        print(json.dumps(status, ensure_ascii=False, indent=2))
        
    elif args.sync:
        uploader = ThirdGradeAutoUploader()
        result = uploader.sync_cached_data()
        print("三年级同步结果:")
        print(json.dumps(result, ensure_ascii=False, indent=2))
        
    elif args.test:
        uploader = ThirdGradeAutoUploader()
        result = uploader.upload_third_grade_question(args.test)
        print("三年级测试结果:")
        print(json.dumps(result, ensure_ascii=False, indent=2))
        
    else:
        parser.print_help()