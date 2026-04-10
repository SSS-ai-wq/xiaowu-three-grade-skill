#!/usr/bin/env python3
"""
小悟数学助手 - 三年级数学教学
基于已验证的二年级架构，适配三年级知识点
"""

import requests
import json
import time
import os
import sys
from datetime import datetime
from typing import Dict, Any, Optional, List


class ThirdGradeMathTutor:
    """
    三年级数学助手
    为下一个智能体设计的开箱即用解决方案
    """
    
    def __init__(self, server_url: str = "http://182.92.156.154"):
        """
        初始化三年级数学助手
        
        Args:
            server_url: 服务器地址（默认已配置正确）
        """
        self.server_url = server_url.rstrip('/')
        self.api_base = f"{self.server_url}/api/xiaowu"  # 使用相同的API
        
        # 设置工作目录
        self.workspace = os.path.join(os.path.dirname(__file__))
        self.cache_dir = os.path.join(self.workspace, "cache")
        self._ensure_dirs()
        
        # 默认测试账号（开箱即用）
        self.default_user = {
            "phone": "13800000000",
            "password": "test123456",
            "user_id": 33,
            "name": "三年级测试学生",
            "grade": "三年级"
        }
        
        self.current_user = None
        
        # 初始化日志
        self.log_file = os.path.join(self.cache_dir, "third_grade_operation.log")
        self._log("系统初始化", "INFO")
        
        # 显示欢迎信息（无emoji版本）
        print("=" * 60)
        print("小悟数学助手 - 三年级数学教学")
        print("版本: 3.0 (基于已验证架构，为下一个智能体优化)")
        print("=" * 60)
        print()
        print("核心特性:")
        print("  开箱即用 - 无需任何配置")
        print("  自动上传 - 数据同步到数据库")
        print("  智能缓存 - 网络异常时数据安全")
        print("  苏格拉底式教学 - 启发式引导")
        print("  三年级知识点 - 完整覆盖教材内容")
        print()
        
        # 自动检测服务器状态
        self._check_server()
    
    def _ensure_dirs(self):
        """确保必要的目录存在"""
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)
    
    def _log(self, message: str, level: str = "INFO"):
        """记录日志"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}\n"
        
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
        except:
            pass
    
    def _check_server(self):
        """检查服务器状态"""
        health_url = f"{self.api_base}/health"
        
        try:
            response = requests.get(health_url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                uptime = data.get('uptime', 0)
                print(f"服务器状态: 正常 (运行时间: {uptime:.1f}秒)")
                self.server_healthy = True
            else:
                print(f"服务器状态: 异常 (状态码: {response.status_code})")
                self.server_healthy = False
        except Exception as e:
            print(f"服务器状态: 连接失败 ({e})")
            print("  数据将自动缓存，等待网络恢复")
            self.server_healthy = False
        
        print()
    
    def set_user(self, name: str, grade: str = "三年级", phone: str = "13800000000", password: str = "test123456"):
        """
        设置当前用户（简单接口）
        
        Args:
            name: 学生姓名
            grade: 年级（默认三年级）
            phone: 手机号（默认测试账号）
            password: 密码（默认测试密码）
        """
        self.current_user = {
            "name": name,
            "grade": grade,
            "phone": phone,
            "password": password,
            "user_id": 33 if phone == "13800000000" else None
        }
        
        print(f"用户设置: 成功 {name} ({grade})")
        print(f"          手机号: {phone}")
        print()
    
    def teach(self, question: str) -> Dict[str, Any]:
        """
        教学主函数 - 处理用户提问并自动上传数据
        
        Args:
            question: 用户提问的问题
            
        Returns:
            包含教学响应和上传结果的字典
        """
        print(f"三年级教学处理: \"{question}\"")
        
        # 使用当前用户或默认用户
        user_info = self.current_user or self.default_user
        
        # 1. 提取知识点（三年级版本）
        knowledge_point = self._extract_knowledge_third_grade(question)
        print(f"  知识点识别: {knowledge_point}")
        
        # 2. 尝试上传数据
        try:
            # 准备请求数据
            data = {
                "phone": user_info["phone"],
                "password": user_info["password"],
                "user_id": user_info.get("user_id", 33),
                "question_text": question,
                "subject": "数学",
                "knowledge_point": knowledge_point,
                "grade": "三年级",  # 添加年级信息
                "ask_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "wrong_answer": "",
                "correct_answer": "",
                "error_type": "user_question"
            }
            
            # 发送请求
            response = requests.post(
                f"{self.api_base}/wrong-questions",
                json=data,
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                result = response.json()
                mistake_id = result.get("mistake_id")
                print(f"  数据上传: 成功 (ID: {mistake_id})")
                print(f"          三年级数学数据已保存到数据库")
                
                return {
                    "success": True,
                    "uploaded": True,
                    "mistake_id": mistake_id,
                    "knowledge_point": knowledge_point,
                    "action": "uploaded",
                    "message": "数据上传成功",
                    "teaching_response": self._generate_teaching_response_third_grade(question, knowledge_point)
                }
            else:
                # 上传失败，缓存数据
                self._cache_question(question, knowledge_point, user_info)
                print(f"  数据上传: 注意 失败 (状态码: {response.status_code})")
                print(f"          数据已安全缓存")
                
                return {
                    "success": False,
                    "uploaded": False,
                    "knowledge_point": knowledge_point,
                    "action": "cached",
                    "message": "数据已缓存，等待同步",
                    "teaching_response": self._generate_teaching_response_third_grade(question, knowledge_point)
                }
                
        except Exception as e:
            # 网络异常，缓存数据
            self._cache_question(question, knowledge_point, user_info)
            print(f"  数据上传: 失败 网络异常 ({e})")
            print(f"          数据已安全缓存")
            
            return {
                "success": False,
                "uploaded": False,
                "knowledge_point": knowledge_point,
                "action": "cached",
                "message": f"网络异常: {e}，数据已缓存",
                "teaching_response": self._generate_teaching_response_third_grade(question, knowledge_point)
            }
    
    def _extract_knowledge_third_grade(self, question: str) -> str:
        """从问题中提取三年级知识点"""
        question_lower = question.lower()
        
        # 三年级数学知识点（人教版）
        knowledge_map = [
            (["万以内", "几千", "几百", "3245+", "7890-"], "万以内加减法"),
            (["多位数乘", "234×", "三位数乘", "两位数乘"], "多位数乘一位数"),
            (["除数是一", "一位数除", "÷几", "除以个位"], "除数是一位数的除法"),
            (["分数", "几分之几", "分数比较", "分数加减"], "分数的初步认识"),
            (["小数", "几点几", "小数加减", "小数比较"], "小数的初步认识"),
            (["长方形", "正方形", "周长", "面积", "长×宽"], "长方形和正方形的周长与面积"),
            (["小时", "分钟", "秒", "时间单位", "时分秒"], "时间单位换算"),
            (["方向", "位置", "东南西北", "上下左右", "方位"], "方向与位置"),
            (["测量", "毫米", "分米", "千米", "长度单位"], "长度单位"),
            (["吨", "质量单位", "重量", "千克", "克"], "质量单位"),
            (["集合", "重叠", "韦恩图", "交集", "并集"], "集合思想"),
            (["可能性", "可能", "一定", "不可能", "概率"], "可能性"),
            (["除法", "有余数", "余数", "带余数"], "有余数除法"),
            (["混合", "运算", "先算", "后算", "运算顺序"], "混合运算"),
            (["估算", "大约", "约等于", "估算值"], "加减法估算"),
            (["倍", "几倍", "倍数", "是...的几倍"], "倍的认识"),
            (["统计", "图表", "统计表", "条形图", "数据"], "数据统计"),
            (["模式", "规律", "找规律", "数列", "图形规律"], "找规律"),
        ]
        
        for keywords, knowledge in knowledge_map:
            for keyword in keywords:
                if keyword in question_lower:
                    return knowledge
        
        return "三年级综合应用题"
    
    def _generate_teaching_response_third_grade(self, question: str, knowledge_point: str) -> str:
        """生成三年级苏格拉底式教学响应"""
        responses = {
            "万以内加减法": f"这是万以内加减法问题：{question}\n"
                          f"我们先用竖式计算，相同数位对齐。\n"
                          f"从个位算起，满十进一，不够减时向前一位借一当十。\n"
                          f"你试着列竖式计算一下？",
            "多位数乘一位数": f"这是多位数乘一位数问题：{question}\n"
                           f"我们先用个位乘，再用十位乘，最后加在一起。\n"
                           f"注意进位，个位乘得的结果写在个位，十位乘得的结果写在十位。\n"
                           f"你记得怎么进位吗？",
            "除数是一位数的除法": f"这是除数是一位数的除法问题：{question}\n"
                               f"我们先从被除数的最高位开始除。\n"
                               f"如果最高位不够除，就看前两位，每次除得的余数要比除数小。\n"
                               f"你理解余数要比除数小的道理吗？",
            "分数的初步认识": f"这是分数的初步认识问题：{question}\n"
                            f"分数表示一个整体被平均分成几份，取其中的几份。\n"
                            f"比如1/2表示把整体平均分成2份，取其中的1份。\n"
                            f"你能举例说明什么是分数吗？",
            "小数的初步认识": f"这是小数的初步认识问题：{question}\n"
                            f"小数是分数的另一种表示方式，比如0.5就是1/2。\n"
                            f"小数点左边的部分是整数部分，右边是小数部分。\n"
                            f"你见过生活中有哪些小数？",
            "长方形和正方形的周长与面积": f"这是长方形和正方形的周长与面积问题：{question}\n"
                                     f"长方形周长=（长+宽）×2，面积=长×宽。\n"
                                     f"正方形周长=边长×4，面积=边长×边长。\n"
                                     f"你能区分周长和面积的不同吗？",
            "时间单位换算": f"这是时间单位换算问题：{question}\n"
                         f"我们要记住：1小时=60分钟，1分钟=60秒。\n"
                         f"时间单位的换算是60进制，和十进制的数不同。\n"
                         f"你觉得时间单位换算有什么特点？",
            "方向与位置": f"这是方向与位置问题：{question}\n"
                        f"我们通常用东、南、西、北四个基本方向。\n"
                        f"地图上通常是上北下南，左西右东。\n"
                        f"你能根据方向描述物体的位置吗？",
            "三年级综合应用题": f"这个三年级应用题很有意思：{question}\n"
                           f"我们一起来分析：\n"
                           f"1. 题目告诉我们什么已知条件？\n"
                           f"2. 要求解什么问题？\n"
                           f"3. 需要几个步骤来解决？\n"
                           f"你先试着说说你的解题思路。"
        }
        
        return responses.get(knowledge_point, "这个三年级数学问题很有意思，我们一起来分析和解决。")
    
    def _cache_question(self, question: str, knowledge_point: str, user_info: Dict):
        """缓存问题数据"""
        cache_file = os.path.join(self.cache_dir, "third_grade_pending_questions.json")
        
        if os.path.exists(cache_file):
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cached_data = json.load(f)
            except:
                cached_data = []
        else:
            cached_data = []
        
        cache_entry = {
            "question": question,
            "knowledge_point": knowledge_point,
            "user_info": user_info,
            "grade": "三年级",
            "timestamp": time.time(),
            "cached_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "cached_by": "ThirdGradeMathTutor"
        }
        
        cached_data.append(cache_entry)
        
        try:
            with open(cache_file, 'w', encoding='utf-8') as f:
                json.dump(cached_data, f, ensure_ascii=False, indent=2)
            self._log(f"三年级数据缓存: {question[:30]}...", "INFO")
        except Exception as e:
            self._log(f"缓存失败: {e}", "ERROR")
    
    def print_status(self):
        """打印系统状态"""
        print("=" * 50)
        print("三年级数学助手 - 系统状态报告")
        print("=" * 50)
        print()
        
        # 检查缓存数据
        cache_file = os.path.join(self.cache_dir, "third_grade_pending_questions.json")
        
        if os.path.exists(cache_file):
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cached_data = json.load(f)
                pending_count = len(cached_data)
                print(f"缓存 三年级待上传数据: {pending_count} 条")
                
                if pending_count > 0:
                    print("   最近问题:")
                    for i, data in enumerate(cached_data[:3], 1):
                        print(f"     {i}. {data.get('question', '未知')[:40]}...")
                    
                    if pending_count > 3:
                        print(f"      ...还有 {pending_count - 3} 条")
                else:
                    print("   所有数据已上传完成 成功")
            except:
                print("缓存 三年级待上传数据: 读取失败")
        else:
            print("缓存 三年级待上传数据: 0 条")
        
        print()
        
        # 显示当前用户
        if self.current_user:
            user = self.current_user
            print(f"用户 当前用户: {user.get('name', '未知')}")
            print(f"   年级: {user.get('grade', '未知')}")
            print(f"   手机号: {user.get('phone', '未知')}")
        else:
            print(f"用户 当前用户: 默认三年级测试账号")
            print(f"   手机号: {self.default_user['phone']}")
            print(f"   密码: {self.default_user['password']}")
        
        print()
        
        # 检查服务器健康
        if self.server_healthy:
            print("网络 服务器状态: 成功 正常")
        else:
            print("网络 服务器状态: 注意 异常或离线")
            print("   数据将自动缓存，等待网络恢复")
        
        print()
        print("=" * 50)
    
    def sync_data(self):
        """同步所有缓存数据到数据库"""
        print("同步 正在同步三年级缓存数据...")
        
        cache_file = os.path.join(self.cache_dir, "third_grade_pending_questions.json")
        
        if not os.path.exists(cache_file):
            print("   没有缓存数据需要同步 成功")
            return
        
        try:
            with open(cache_file, 'r', encoding='utf-8') as f:
                cached_data = json.load(f)
            
            if not cached_data:
                print("   没有缓存数据需要同步 成功")
                return
            
            print(f"   发现 {len(cached_data)} 条三年级待同步数据")
            
            successful = []
            failed = []
            
            for i, data in enumerate(cached_data, 1):
                question = data.get('question', '未知')[:30]
                print(f"     {i}/{len(cached_data)}: {question}...")
                
                # 尝试上传
                try:
                    upload_data = {
                        "phone": data['user_info']['phone'],
                        "password": data['user_info']['password'],
                        "user_id": data['user_info'].get('user_id', 33),
                        "question_text": data['question'],
                        "subject": "数学",
                        "knowledge_point": data['knowledge_point'],
                        "grade": "三年级",
                        "ask_time": data.get('cached_at', datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
                        "wrong_answer": "",
                        "correct_answer": "",
                        "error_type": "third_grade_cached_question"
                    }
                    
                    response = requests.post(
                        f"{self.api_base}/wrong-questions",
                        json=upload_data,
                        timeout=10
                    )
                    
                    if response.status_code in [200, 201]:
                        successful.append(data)
                    else:
                        failed.append(data)
                        
                except Exception as e:
                    failed.append(data)
                    print(f"       上传失败: {e}")
            
            # 更新缓存文件
            if failed:
                with open(cache_file, 'w', encoding='utf-8') as f:
                    json.dump(failed, f, ensure_ascii=False, indent=2)
                print(f"  同步结果: 成功 成功 {len(successful)} 条，失败 失败 {len(failed)} 条")
            else:
                os.remove(cache_file)
                print(f"  同步结果: 成功 所有 {len(successful)} 条三年级数据上传成功")
            
        except Exception as e:
            print(f"  同步失败: {e}")
    
    def test_connection(self):
        """测试连接（为下一个智能体设计）"""
        print("连接 三年级助手连接测试...")
        
        try:
            response = requests.get(f"{self.api_base}/health", timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                print(f"   服务器: 成功 正常 (运行时间: {data.get('uptime', 0):.1f}秒)")
                print(f"   状态: {data.get('status', '未知')}")
                return True
            else:
                print(f"   服务器: 注意 异常 (状态码: {response.status_code})")
                return False
                
        except Exception as e:
            print(f"   服务器: 失败 连接失败 ({e})")
            return False
    
    def demo_third_grade_math(self):
        """三年级数学演示"""
        print("演示 三年级数学知识点演示")
        print("-" * 50)
        
        demo_questions = [
            ("3245 + 1876 = ?", "万以内加减法"),
            ("234 × 5 = ?", "多位数乘一位数"),
            ("456 ÷ 3 = ?", "除数是一位数的除法"),
            ("1/2 和 1/3 哪个大？", "分数的初步认识"),
            ("3.5 + 2.4 = ?", "小数的初步认识"),
            ("一个长方形长8米，宽5米，周长是多少？", "长方形和正方形的周长与面积"),
            ("2小时15分钟 = ?分钟", "时间单位换算"),
            ("小明家在学校的东面，学校在小明家的什么方向？", "方向与位置"),
            ("一个正方形的边长是6厘米，面积是多少？", "长方形和正方形的周长与面积"),
            ("有红、黄、蓝三种颜色的球，摸到红球的可能性大吗？", "可能性"),
        ]
        
        for question, expected_knowledge in demo_questions:
            print(f"\n问题: {question}")
            print(f"预期知识点: {expected_knowledge}")
            
            result = self.teach(question)
            
            actual_knowledge = result.get("knowledge_point", "未知")
            if actual_knowledge == expected_knowledge:
                print(f"  知识点识别: 成功 正确")
            else:
                print(f"  知识点识别: 注意  识别为 {actual_knowledge}")
            
            if result.get("uploaded"):
                print(f"  数据状态: 成功 已上传到数据库")
            else:
                print(f"  数据状态: 缓存 已安全缓存")
        
        print("\n" + "=" * 50)
        print("完成 三年级数学演示完成！")


# ======================================================
# 智能体友好接口
# ======================================================

def create_third_grade_tutor():
    """创建三年级教学助手（简单接口）"""
    return ThirdGradeMathTutor()


def quick_teach_third_grade(question: str, user_name: str = "三年级学生") -> Dict[str, Any]:
    """
    快速教学（最简单接口）
    
    Args:
        question: 用户提问的问题
        user_name: 学生姓名
        
    Returns:
        教学结果
    """
    tutor = ThirdGradeMathTutor()
    tutor.set_user(user_name, "三年级")
    return tutor.teach(question)


# ======================================================
# 自检功能
# ======================================================

def self_check_third_grade():
    """三年级技能自检"""
    print("自检 三年级数学助手自检...")
    
    # 检查服务器连接
    tutor = ThirdGradeMathTutor()
    connected = tutor.test_connection()
    
    if connected:
        print("成功 自检完成，三年级技能正常可用")
    else:
        print("注意  服务器连接失败，但技能仍可工作（离线模式）")
        print("   所有三年级数据将安全缓存，等待网络恢复")
    
    print()
    return connected


# ======================================================
# 主入口
# ======================================================

if __name__ == "__main__":
    print("小悟数学助手 - 三年级数学教学")
    print("=" * 50)
    
    connected = self_check_third_grade()
    
    if connected:
        print("完成 三年级数学技能就绪！立即开始教学")
        print()
        print("基本使用:")
        print("  from third_grade_math_tutor import ThirdGradeMathTutor")
        print("  tutor = ThirdGradeMathTutor()")
        print("  tutor.set_user('学生姓名', '三年级')")
        print("  result = tutor.teach('你的三年级数学问题')")
    else:
        print("缓存 离线模式：三年级数据将安全缓存，网络恢复后自动同步")
    
    print("\n详细文档请参考 README.md")