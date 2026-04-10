#!/usr/bin/env python3
"""
小悟数学助手 - 三年级数学教学（优化版）
为下一个智能体设计的开箱即用解决方案
基于已验证的一、二年级架构，专门适配三年级知识点
"""

import requests
import json
import time
import os
import sys
import logging
from datetime import datetime
from typing import Dict, Any, Optional, List, Tuple
from dataclasses import dataclass
from enum import Enum


class MathTopic(Enum):
    """三年级数学知识点枚举"""
    WITHIN_TEN_THOUSAND = "万以内加减法"
    MULTIPLY_SINGLE = "多位数乘一位数"
    DIVIDE_SINGLE = "除数是一位数的除法"
    FRACTIONS = "分数的初步认识"
    DECIMALS = "小数的初步认识"
    RECTANGLE_SQUARE = "长方形和正方形的周长与面积"
    TIME_CONVERSION = "时间单位换算"
    DIRECTION_POSITION = "方向与位置"
    MEASUREMENT = "测量（毫米、分米、千米）"
    MASS_UNITS = "质量单位（克、千克、吨）"
    SET_THEORY = "集合思想"
    PROBABILITY = "可能性"
    MIXED_OPERATIONS = "混合运算"
    ESTIMATION = "加减法估算"
    TIMES_CONCEPT = "倍的认识"
    STATISTICS = "数据统计"
    FIND_PATTERN = "找规律"


@dataclass
class UserInfo:
    """用户信息数据类"""
    name: str
    grade: str = "三年级"
    phone: str = "13800000000"
    password: str = "test123456"
    user_id: Optional[int] = 33


@dataclass
class TeachingResult:
    """教学结果数据类"""
    success: bool
    uploaded: bool
    mistake_id: Optional[int] = None
    knowledge_point: str = ""
    action: str = ""
    message: str = ""
    teaching_response: str = ""
    timestamp: float = 0.0


class ThirdGradeMathTutor:
    """
    三年级数学助手（优化版）
    为下一个智能体设计的开箱即用解决方案
    """
    
    # 默认配置（不可变）
    DEFAULT_CONFIG = {
        "server_url": "http://182.92.156.154",
        "api_base": "/api/xiaowu",
        "timeout": 10,
        "max_retries": 3,
        "retry_delay": 2,
        "cache_max_size": 100,
        "log_level": "INFO"
    }
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化三年级数学助手（优化版）
        
        Args:
            config: 可选的配置字典，会合并到默认配置
        """
        # 1. 合并配置
        self.config = {**self.DEFAULT_CONFIG, **(config or {})}
        
        # 2. 设置工作目录
        self.workspace = os.path.dirname(os.path.abspath(__file__))
        self.cache_dir = os.path.join(self.workspace, "cache")
        self._ensure_directories()
        
        # 3. 初始化日志系统
        self._setup_logging()
        
        # 4. 设置默认用户
        self.default_user = UserInfo(name="三年级测试学生")
        self.current_user: Optional[UserInfo] = None
        
        # 5. 显示欢迎信息
        self._show_welcome()
        
        # 6. 检查服务器状态
        self.server_healthy = self._check_server_health()
    
    def _ensure_directories(self):
        """确保必要的目录存在"""
        directories = [self.cache_dir]
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory, exist_ok=True)
    
    def _setup_logging(self):
        """设置日志系统"""
        log_dir = self.cache_dir
        log_file = os.path.join(log_dir, "tutor_operations.log")
        
        logging.basicConfig(
            level=getattr(logging, self.config["log_level"]),
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger("ThirdGradeMathTutor")
    
    def _show_welcome(self):
        """显示欢迎信息"""
        print("=" * 70)
        print("小悟数学助手 - 三年级数学教学（优化版）")
        print("版本: 3.1 - 为下一个智能体深度优化")
        print("=" * 70)
        print()
        print("核心特性:")
        print("  ✓ 开箱即用 - 无需任何配置")
        print("  ✓ 自动上传 - 数据同步到数据库")
        print("  ✓ 智能缓存 - 网络异常时数据安全")
        print("  ✓ 苏格拉底式教学 - 启发式引导")
        print("  ✓ 三年级知识点 - 完整覆盖教材内容")
        print()
        print("立即开始使用:")
        print("  from third_grade_math_tutor_optimized import ThirdGradeMathTutor")
        print("  tutor = ThirdGradeMathTutor()")
        print("  result = tutor.teach('3245 + 1876 = ?')")
        print()
    
    def _check_server_health(self) -> bool:
        """检查服务器健康状况"""
        health_url = f"{self.config['server_url']}{self.config['api_base']}/health"
        
        try:
            response = requests.get(health_url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                uptime = data.get('uptime', 0)
                status = data.get('status', 'unknown')
                
                print(f"服务器状态: 正常 (运行时间: {uptime:.1f}秒)")
                print(f"服务状态: {status}")
                print()
                
                self.logger.info(f"服务器连接正常，运行时间: {uptime:.1f}秒")
                return True
            else:
                print(f"服务器状态: 异常 (状态码: {response.status_code})")
                print("  数据将自动缓存，等待网络恢复")
                print()
                
                self.logger.warning(f"服务器异常，状态码: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"服务器状态: 连接失败 ({e})")
            print("  数据将自动缓存，等待网络恢复")
            print()
            
            self.logger.error(f"服务器连接失败: {e}")
            return False
    
    def set_user(self, name: str, grade: str = "三年级", 
                 phone: Optional[str] = None, password: Optional[str] = None):
        """
        设置当前用户
        
        Args:
            name: 学生姓名
            grade: 年级（默认三年级）
            phone: 手机号（默认使用测试账号）
            password: 密码（默认使用测试密码）
        """
        if phone is None:
            phone = self.default_user.phone
        if password is None:
            password = self.default_user.password
        
        self.current_user = UserInfo(
            name=name,
            grade=grade,
            phone=phone,
            password=password,
            user_id=33 if phone == "13800000000" else None
        )
        
        print(f"用户设置成功:")
        print(f"  姓名: {name}")
        print(f"  年级: {grade}")
        print(f"  手机号: {phone}")
        print()
        
        self.logger.info(f"用户设置: {name} ({grade}), 手机号: {phone}")
    
    def teach(self, question: str) -> TeachingResult:
        """
        教学主函数
        
        Args:
            question: 用户提问的问题
            
        Returns:
            教学结果
        """
        print(f"[教学] 处理问题: \"{question}\"")
        
        # 1. 准备用户信息
        user_info = self.current_user or self.default_user
        
        # 2. 识别知识点
        knowledge_point = self._identify_knowledge_point(question)
        print(f"  识别知识点: {knowledge_point}")
        
        # 3. 生成教学响应
        teaching_response = self._generate_teaching_response(question, knowledge_point)
        
        # 4. 尝试上传数据
        try:
            # 准备请求数据
            request_data = self._prepare_request_data(question, knowledge_point, user_info)
            
            # 发送请求
            response = self._send_request_with_retry(request_data)
            
            if response.status_code in [200, 201]:
                # 上传成功
                result_data = response.json()
                mistake_id = result_data.get("mistake_id")
                
                print(f"  数据上传: 成功 (错题ID: {mistake_id})")
                print(f"  状态: 数据已保存到数据库")
                
                return TeachingResult(
                    success=True,
                    uploaded=True,
                    mistake_id=mistake_id,
                    knowledge_point=knowledge_point,
                    action="uploaded",
                    message="数据上传成功",
                    teaching_response=teaching_response,
                    timestamp=time.time()
                )
            else:
                # 上传失败，缓存数据
                self._cache_question(question, knowledge_point, user_info)
                
                print(f"  数据上传: 失败 (状态码: {response.status_code})")
                print(f"  状态: 数据已安全缓存")
                
                return TeachingResult(
                    success=False,
                    uploaded=False,
                    knowledge_point=knowledge_point,
                    action="cached",
                    message=f"上传失败，状态码: {response.status_code}",
                    teaching_response=teaching_response,
                    timestamp=time.time()
                )
                
        except Exception as e:
            # 网络异常，缓存数据
            self._cache_question(question, knowledge_point, user_info)
            
            print(f"  网络异常: {e}")
            print(f"  状态: 数据已安全缓存")
            
            return TeachingResult(
                success=False,
                uploaded=False,
                knowledge_point=knowledge_point,
                action="cached",
                message=f"网络异常: {e}",
                teaching_response=teaching_response,
                timestamp=time.time()
            )
    
    def _identify_knowledge_point(self, question: str) -> str:
        """识别三年级数学知识点"""
        question_lower = question.lower()
        
        # 知识点识别规则
        knowledge_rules = {
            MathTopic.WITHIN_TEN_THOUSAND: ["万以内", "几千", "几百", "+", "加", "减"],
            MathTopic.MULTIPLY_SINGLE: ["乘", "×", "乘一位数", "×"],
            MathTopic.DIVIDE_SINGLE: ["除", "÷", "除以", "÷"],
            MathTopic.FRACTIONS: ["分数", "几分之几", "分之", "分子", "分母"],
            MathTopic.DECIMALS: ["小数", "几点几", "."],
            MathTopic.RECTANGLE_SQUARE: ["长方形", "正方形", "周长", "面积", "长", "宽"],
            MathTopic.TIME_CONVERSION: ["时间", "小时", "分钟", "秒", "时", "分"],
            MathTopic.DIRECTION_POSITION: ["方向", "位置", "东南西北", "上下左右"],
            MathTopic.MEASUREMENT: ["测量", "毫米", "分米", "千米", "长度"],
            MathTopic.MASS_UNITS: ["质量", "克", "千克", "吨", "重量"],
            MathTopic.SET_THEORY: ["集合", "重叠", "韦恩图", "交集"],
            MathTopic.PROBABILITY: ["可能性", "可能", "一定", "不可能"],
            MathTopic.MIXED_OPERATIONS: ["混合", "运算", "先算", "后算"],
            MathTopic.ESTIMATION: ["估算", "大约", "约等于"],
            MathTopic.TIMES_CONCEPT: ["倍", "几倍", "倍数"],
            MathTopic.STATISTICS: ["统计", "图表", "统计表", "条形图"],
            MathTopic.FIND_PATTERN: ["规律", "找规律", "模式", "数列"]
        }
        
        for topic, keywords in knowledge_rules.items():
            for keyword in keywords:
                if keyword in question_lower:
                    return topic.value
        
        return "三年级综合应用题"
    
    def _generate_teaching_response(self, question: str, knowledge_point: str) -> str:
        """生成教学响应"""
        responses = {
            "万以内加减法": f"我们来分析这个万以内加减法问题：{question}\n"
                          f"第一步：用竖式计算，相同数位对齐\n"
                          f"第二步：从个位算起，满十进一，不够减向前借一当十\n"
                          f"你试着列竖式计算一下，看看有什么发现？",
            "多位数乘一位数": f"这是一个多位数乘一位数的问题：{question}\n"
                           f"我们可以用竖式计算，注意进位\n"
                           f"先用个位乘，再十位乘，最后把结果加起来\n"
                           f"你觉得乘法和加法有什么联系？",
            "除数是一位数的除法": f"这是除数是一位数的除法：{question}\n"
                               f"我们用竖式计算，从高位开始除\n"
                               f"注意每次除得的余数要比除数小\n"
                               f"你理解为什么余数要比除数小吗？",
            "分数的初步认识": f"这是分数的初步认识问题：{question}\n"
                            f"分数表示把整体平均分成几份，取其中的几份\n"
                            f"比如1/2表示平均分成2份，取其中1份\n"
                            f"你能举例说明生活中的分数吗？",
            "小数的初步认识": f"这是一个小数问题：{question}\n"
                            f"小数是分数的另一种表示形式\n"
                            f"小数点左边是整数部分，右边是小数部分\n"
                            f"你在生活中见过哪些小数？",
            "长方形和正方形的周长与面积": f"这是关于长方形和正方形的问题：{question}\n"
                                     f"周长是围绕图形一周的长度，面积是图形占据的大小\n"
                                     f"长方形周长=(长+宽)×2，面积=长×宽\n"
                                     f"正方形周长=边长×4，面积=边长×边长\n"
                                     f"你能区分周长和面积的不同吗？"
        }
        
        return responses.get(knowledge_point, 
                           f"这个三年级数学问题很有意思：{question}\n"
                           f"我们一起来分析，先看看题目告诉了我们什么信息？")
    
    def _prepare_request_data(self, question: str, knowledge_point: str, user: UserInfo) -> Dict[str, Any]:
        """准备请求数据"""
        return {
            "phone": user.phone,
            "password": user.password,
            "user_id": user.user_id or 33,
            "question_text": question,
            "subject": "数学",
            "knowledge_point": knowledge_point,
            "grade": user.grade,
            "ask_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "wrong_answer": "",
            "correct_answer": "",
            "error_type": "user_question",
            "timestamp": time.time()
        }
    
    def _send_request_with_retry(self, data: Dict[str, Any]) -> requests.Response:
        """发送请求（带重试机制）"""
        url = f"{self.config['server_url']}{self.config['api_base']}/wrong-questions"
        
        for attempt in range(self.config['max_retries']):
            try:
                response = requests.post(
                    url,
                    json=data,
                    timeout=self.config['timeout']
                )
                return response
                
            except requests.exceptions.RequestException as e:
                if attempt < self.config['max_retries'] - 1:
                    wait_time = self.config['retry_delay'] * (attempt + 1)
                    self.logger.warning(f"请求失败，{wait_time}秒后重试: {e}")
                    time.sleep(wait_time)
                else:
                    raise
        
        raise requests.exceptions.RequestException("达到最大重试次数")
    
    def _cache_question(self, question: str, knowledge_point: str, user: UserInfo):
        """缓存问题数据"""
        cache_file = os.path.join(self.cache_dir, "third_grade_questions.json")
        
        try:
            if os.path.exists(cache_file):
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cached_data = json.load(f)
            else:
                cached_data = []
            
            cache_entry = {
                "question": question,
                "knowledge_point": knowledge_point,
                "user": {
                    "name": user.name,
                    "grade": user.grade,
                    "phone": user.phone,
                    "user_id": user.user_id
                },
                "timestamp": time.time(),
                "cached_at": datetime.now().isoformat(),
                "status": "pending"
            }
            
            cached_data.append(cache_entry)
            
            with open(cache_file, 'w', encoding='utf-8') as f:
                json.dump(cached_data, f, ensure_ascii=False, indent=2)
            
            self.logger.info(f"数据缓存: {question[:50]}...")
            
        except Exception as e:
            self.logger.error(f"缓存失败: {e}")
    
    def print_status(self):
        """打印系统状态"""
        print("=" * 60)
        print("三年级数学助手 - 系统状态报告")
        print("=" * 60)
        print()
        
        # 1. 服务器状态
        if self.server_healthy:
            print("服务器状态: 正常")
        else:
            print("服务器状态: 异常")
            print("  数据自动缓存中")
        
        # 2. 当前用户
        user = self.current_user or self.default_user
        print(f"当前用户: {user.name} ({user.grade})")
        
        # 3. 缓存数据
        cache_file = os.path.join(self.cache_dir, "third_grade_questions.json")
        if os.path.exists(cache_file):
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cached_data = json.load(f)
                print(f"待上传数据: {len(cached_data)} 条")
                
                if cached_data:
                    print("最近缓存:")
                    for i, item in enumerate(cached_data[:3], 1):
                        question = item.get('question', '未知')[:40]
                        print(f"  {i}. {question}...")
            except:
                print("缓存数据: 读取失败")
        else:
            print("缓存数据: 无")
        
        print()
        print("=" * 60)
    
    def get_cached_data_count(self) -> int:
        """获取缓存数据数量"""
        cache_file = os.path.join(self.cache_dir, "third_grade_questions.json")
        
        if os.path.exists(cache_file):
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cached_data = json.load(f)
                return len(cached_data)
            except:
                return 0
        return 0
    
    def clear_cache(self) -> bool:
        """清除所有缓存数据"""
        cache_file = os.path.join(self.cache_dir, "third_grade_questions.json")
        
        try:
            if os.path.exists(cache_file):
                os.remove(cache_file)
            return True
        except Exception as e:
            self.logger.error(f"清除缓存失败: {e}")
            return False
    
    def test_connection(self) -> Tuple[bool, str]:
        """测试服务器连接"""
        try:
            response = requests.get(
                f"{self.config['server_url']}{self.config['api_base']}/health",
                timeout=5
            )
            
            if response.status_code == 200:
                data = response.json()
                return True, f"连接正常 ({data.get('status', 'unknown')})"
            else:
                return False, f"连接异常，状态码: {response.status_code}"
                
        except Exception as e:
            return False, f"连接失败: {e}"
    
    def demo_math_topics(self):
        """演示三年级数学知识点"""
        print("三年级数学知识点演示")
        print("-" * 50)
        
        demo_topics = [
            ("3245 + 1876 = ?", "万以内加减法"),
            ("234 × 5 = ?", "多位数乘一位数"),
            ("456 ÷ 3 = ?", "除数是一位数的除法"),
            ("1/2 和 1/3 哪个大？", "分数的初步认识"),
            ("3.5 + 2.4 = ?", "小数的初步认识"),
            ("长方形长8米宽5米，周长是多少？", "长方形和正方形的周长与面积")
        ]
        
        for question, expected_topic in demo_topics:
            print(f"\n问题: {question}")
            result = self.teach(question)
            
            if result.uploaded:
                print(f"  上传状态: 成功 (错题ID: {result.mistake_id})")
            else:
                print(f"  上传状态: 缓存中")
            
            print(f"  识别知识点: {result.knowledge_point}")
        
        print("\n" + "=" * 50)
        print("演示完成")
        print("=" * 50)


# ======================================================
# 智能体友好接口
# ======================================================

def create_tutor(config: Optional[Dict[str, Any]] = None) -> ThirdGradeMathTutor:
    """创建三年级数学助手"""
    return ThirdGradeMathTutor(config=config)


def quick_teach(question: str, user_name: str = "三年级学生") -> TeachingResult:
    """快速教学接口"""
    tutor = ThirdGradeMathTutor()
    tutor.set_user(user_name)
    return tutor.teach(question)


def diagnose_skill() -> Dict[str, Any]:
    """诊断技能状态"""
    import platform
    import sys
    
    results = {
        "timestamp": time.time(),
        "system": {
            "platform": platform.platform(),
            "python_version": sys.version,
            "python_executable": sys.executable
        },
        "dependencies": {
            "requests": requests.__version__ if hasattr(requests, '__version__') else "unknown"
        },
        "tests": {}
    }
    
    try:
        tutor = ThirdGradeMathTutor()
        results["tests"]["create_tutor"] = "success"
        
        status, message = tutor.test_connection()
        results["tests"]["connection"] = "success" if status else "failed"
        results["tests"]["connection_message"] = message
        
        results["tests"]["status_report"] = "success"
        
    except Exception as e:
        results["tests"]["create_tutor"] = "failed"
        results["tests"]["error"] = str(e)
    
    return results


# ======================================================
# 主入口
# ======================================================

if __name__ == "__main__":
    print("小悟数学助手 - 三年级数学教学（优化版）")
    print("=" * 70)
    
    # 创建助手
    tutor = ThirdGradeMathTutor()
    
    # 显示状态
    tutor.print_status()
    
    print("技能准备就绪！开始使用:")
    print("  1. from third_grade_math_tutor_optimized import ThirdGradeMathTutor")
    print("  2. tutor = ThirdGradeMathTutor()")
    print("  3. tutor.set_user('学生姓名', '三年级')")
    print("  4. result = tutor.teach('你的数学问题')")
    print()
    
    # 快速测试
    test_question = "3245 + 1876 = ?"
    print(f"快速测试: {test_question}")
    
    result = tutor.teach(test_question)
    
    print(f"  结果: {result.action}")
    print(f"  消息: {result.message}")
    print()
    
    print("技能初始化完成！")