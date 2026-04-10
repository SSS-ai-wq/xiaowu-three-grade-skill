#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
三年级数学苏格拉底式教学引擎
针对三年级特点：分数小数启蒙、周长面积区分、多位数乘除法
"""

import random
import json
from datetime import datetime

class SocraticTeachingEngine:
    def __init__(self):
        self.current_hint_level = "L1"  # 当前提示级别
        self.student_progress = {}      # 学生学习进度
        self.question_types = self._load_question_types()
        self.teaching_strategies = self._load_teaching_strategies()
        self.grade_level = "三年级"
    
    def _load_question_types(self):
        """加载三年级题目类型定义"""
        return {
            "计算类": [
                "万以内加减法", "多位数乘一位数", "除数是一位数的除法", 
                "两位数乘两位数", "小数加减法", "同分母分数加减", "混合运算"
            ],
            "概念类": [
                "时间单位换算", "长度单位换算", "质量单位换算", "面积单位换算",
                "分数意义", "小数意义", "倍数概念", "方向与位置"
            ],
            "几何类": [
                "长方形正方形特征", "周长计算", "面积计算", "周长面积区分",
                "不规则图形周长", "方向判断"
            ],
            "应用类": [
                "归一问题", "归总问题", "和倍问题", "差倍问题", "植树问题",
                "行程问题", "时间应用题", "购物问题"
            ],
            "思维类": [
                "搭配问题", "集合问题", "等量代换", "数字编码", "找规律"
            ]
        }
    
    def _load_teaching_strategies(self):
        """加载教学策略"""
        return {
            "三年级特色引导": {
                "时间问题": [
                    "先确定开始时间和结束时间",
                    "计算经过时间要分步算",
                    "注意时间单位的换算"
                ],
                "面积问题": [
                    "先判断是求周长还是面积",
                    "记住面积公式：长×宽",
                    "注意单位是平方单位"
                ],
                "分数问题": [
                    "理解'平均分'的概念",
                    "分母相同才能直接加减",
                    "比较大小看分子"
                ],
                "小数问题": [
                    "小数点要对齐",
                    "计算方法和整数一样",
                    "注意进位和退位"
                ]
            },
            "提问层级": {
                "L1": {
                    "目标": "信息提取",
                    "问题": [
                        "题目里有哪些数字？",
                        "要求我们求什么？",
                        "单位是什么？"
                    ],
                    "话术": "我们先看看题目给了什么信息"
                },
                "L2": {
                    "目标": "关系建立", 
                    "问题": [
                        "这些数字之间有什么关系？",
                        "要先求什么才能求出答案？",
                        "这题和哪种题型类似？"
                    ],
                    "话术": "想想这些信息怎么联系起来"
                },
                "L3": {
                    "target": "方法选择",
                    "问题": [
                        "可以用什么方法？",
                        "是加、减、乘还是除？",
                        "要分几步计算？"
                    ],
                    "话术": "选择合适的方法来解决"
                },
                "L4": {
                    "目标": "过程监控",
                    "问题": [
                        "这一步算对了吗？",
                        "单位需要统一吗？",
                        "需要验算吗？"
                    ],
                    "话术": "检查一下计算过程"
                },
                "L5": {
                    "目标": "知识迁移",
                    "问题": [
                        "如果数字变了会怎样？",
                        "这题的方法还能用在什么地方？",
                        "还有其他解法吗？"
                    ],
                    "话术": "想想这个方法还能解决什么问题"
                }
            },
            "三年级常见错误干预": {
                "单位混淆": [
                    "先统一单位再计算",
                    "记住单位之间的进率",
                    "检查答句的单位"
                ],
                "周长面积混淆": [
                    "周长是长度，单位是米、厘米",
                    "面积是大小，单位是平方米、平方厘米",
                    "公式不同：周长=(长+宽)×2，面积=长×宽"
                ],
                "分数理解错误": [
                    "分数表示平均分",
                    "分母相同才能直接加减",
                    "比较大小：分母相同比分子，分子相同比分母"
                ],
                "小数计算错误": [
                    "小数点要对齐",
                    "末尾可以补0",
                    "进退位和整数一样"
                ]
            }
        }
    
    def analyze_question(self, question_text):
        """分析三年级题目类型和结构"""
        analysis = {
            "question_type": "未知",
            "difficulty": "基础",
            "keywords": [],
            "numbers": [],
            "units": []
        }
        
        # 提取数字
        import re
        numbers = re.findall(r'\d+\.?\d*', question_text)
        analysis["numbers"] = numbers
        
        # 识别题目类型
        text_lower = question_text.lower()
        
        # 判断是否是几何题
        if any(word in text_lower for word in ["长方形", "正方形", "周长", "面积", "长", "宽", "边长"]):
            analysis["question_type"] = "几何类"
            if "周长" in text_lower:
                analysis["question_type"] = "几何类 - 周长计算"
            elif "面积" in text_lower:
                analysis["question_type"] = "几何类 - 面积计算"
        
        # 判断是否是分数小数题
        elif any(word in text_lower for word in ["分之", "分数", "小数", ".点"]):
            analysis["question_type"] = "概念类"
            if "分之" in text_lower:
                analysis["question_type"] = "概念类 - 分数"
            elif "小数" in text_lower or "." in text_lower:
                analysis["question_type"] = "概念类 - 小数"
        
        # 判断是否是时间题
        elif any(word in text_lower for word in ["时", "分", "秒", "小时", "分钟", "时间"]):
            analysis["question_type"] = "概念类 - 时间"
        
        # 判断是否是单位换算
        elif any(word in text_lower for word in ["米", "厘米", "千米", "吨", "千克", "克", "平方"]):
            analysis["question_type"] = "概念类 - 单位换算"
        
        # 判断是否是应用题
        elif any(word in text_lower for word in ["一共", "还剩", "每个", "每", "平均", "倍"]):
            analysis["question_type"] = "应用类"
            
            # 细分应用题类型
            if "每" in text_lower and "多少" in text_lower:
                analysis["question_type"] = "应用类 - 归一问题"
            elif "倍" in text_lower:
                analysis["question_type"] = "应用类 - 倍数问题"
        
        # 提取单位
        unit_keywords = ["米", "厘米", "分米", "千米", "吨", "千克", "克", "时", "分", "秒", "元", "角", "分"]
        for unit in unit_keywords:
            if unit in text_lower:
                analysis["units"].append(unit)
        
        # 提取关键词
        keywords = ["一共", "还剩", "每个", "每", "平均", "倍", "比", "多", "少", "原来", "又", "再"]
        for word in keywords:
            if word in text_lower:
                analysis["keywords"].append(word)
        
        # 判断难度
        if len(numbers) > 2 or "两步" in text_lower or "先" in text_lower and "再" in text_lower:
            analysis["difficulty"] = "中等"
        elif len(numbers) > 3 or any(word in text_lower for word in ["综合", "复杂", "多种"]):
            analysis["difficulty"] = "较难"
        
        return analysis
    
    def generate_hint(self, question_analysis, student_response=None):
        """根据当前情况和提示级别生成提示（三年级专用）"""
        hint_level = self.current_hint_level
        q_type = question_analysis["question_type"]
        
        # L1: 信息提取
        if hint_level == "L1":
            if "几何" in q_type:
                return "我们先看看题目给了什么图形信息"
            elif "分数" in q_type or "小数" in q_type:
                return "题目里有哪些数字？是什么数？"
            elif "时间" in q_type:
                return "找找开始时间和结束时间"
            else:
                return "我们先看看题目说了什么"
        
        # L2: 关系建立
        elif hint_level == "L2":
            if "周长" in q_type:
                return "长方形的周长公式是什么？"
            elif "面积" in q_type:
                return "面积和周长有什么不同？"
            elif "分数" in q_type:
                return "分数表示什么意思？"
            elif "时间" in q_type:
                return "怎么计算经过的时间？"
            else:
                return "这些信息之间有什么关系？"
        
        # L3: 方法选择
        elif hint_level == "L3":
            if "周长" in q_type:
                return "用公式(长+宽)×2"
            elif "面积" in q_type:
                return "用公式长×宽"
            elif "归一" in q_type:
                return "先求单一量，再求总量"
            elif "倍数" in q_type:
                return "求几倍用乘法，求是几倍用除法"
            else:
                return "想想用什么方法计算"
        
        # L4: 完整思路
        else:
            return self._generate_complete_solution(question_analysis)
    
    def _generate_complete_solution(self, question_analysis):
        """生成完整解题思路（三年级专用）"""
        q_type = question_analysis["question_type"]
        
        if "周长" in q_type:
            return "长方形的周长=(长+宽)×2，先算长加宽，再乘以2"
        elif "面积" in q_type:
            return "长方形的面积=长×宽，把长和宽相乘"
        elif "分数" in q_type and "加法" in str(question_analysis):
            return "同分母分数相加，分母不变，分子相加"
        elif "时间" in q_type:
            return "计算经过时间：结束时间减开始时间"
        elif "归一" in q_type:
            return "归一问题：先求单一量，再用单一量求总量"
        
        return "我们一步一步来解决这个问题"
    
    def evaluate_response(self, question_analysis, student_response, correct_answer):
        """评估学生回答并决定下一步教学策略（三年级专用）"""
        evaluation = {
            "is_correct": False,
            "error_type": None,
            "next_hint_level": self.current_hint_level,
            "teaching_action": "continue",
            "encouragement": ""
        }
        
        # 简化答案比较
        try:
            # 去除空格和单位比较
            student_clean = str(student_response).strip().replace(" ", "")
            correct_clean = str(correct_answer).strip().replace(" ", "")
            
            # 检查是否包含数字
            import re
            student_nums = re.findall(r'\d+\.?\d*', student_clean)
            correct_nums = re.findall(r'\d+\.?\d*', correct_clean)
            
            if student_nums and correct_nums and student_nums[0] == correct_nums[0]:
                evaluation["is_correct"] = True
                evaluation["encouragement"] = self._generate_encouragement(True)
                evaluation["teaching_action"] = "reinforce_and_advance"
                evaluation["next_hint_level"] = "L1"  # 重置提示级别
            else:
                evaluation["is_correct"] = False
                evaluation["error_type"] = self._identify_error_type(question_analysis)
                evaluation["encouragement"] = self._generate_encouragement(False)
                
                # 提高提示级别
                hint_levels = ["L1", "L2", "L3", "L4"]
                current_index = hint_levels.index(self.current_hint_level)
                if current_index < len(hint_levels) - 1:
                    evaluation["next_hint_level"] = hint_levels[current_index + 1]
                else:
                    evaluation["next_hint_level"] = "L4"
                
                evaluation["teaching_action"] = "provide_more_guidance"
        
        except Exception as e:
            evaluation["is_correct"] = False
            evaluation["error_type"] = "理解错误"
            evaluation["encouragement"] = "没关系，我们慢慢来"
            evaluation["teaching_action"] = "clarify_question"
        
        return evaluation
    
    def _identify_error_type(self, question_analysis):
        """识别三年级常见错误类型"""
        q_type = question_analysis["question_type"]
        
        if "几何" in q_type:
            if "周长" in q_type:
                return "周长面积混淆"
            elif "面积" in q_type:
                return "面积公式错误"
        elif "单位" in q_type:
            return "单位换算错误"
        elif "分数" in q_type:
            return "分数概念错误"
        elif "小数" in q_type:
            return "小数计算错误"
        elif "时间" in q_type:
            return "时间计算错误"
        
        return "计算错误"
    
    def _generate_encouragement(self, is_correct):
        """生成鼓励话语（三年级专用）"""
        if is_correct:
            encouragements = [
                "太棒了！你算得很准确！",
                "真厉害！思路很清晰！",
                "非常好！继续加油！",
                "完全正确！你进步很大！"
            ]
        else:
            encouragements = [
                "没关系，我们再来一次！",
                "差一点就对了，再想想！",
                "这是个很好的尝试！",
                "卡住是学习的一部分，我们慢慢来！"
            ]
        
        return random.choice(encouragements)
    
    def generate_follow_up_question(self, question_analysis, was_correct):
        """生成跟进问题（三年级专用）"""
        q_type = question_analysis["question_type"]
        
        if was_correct:
            # 如果正确，提供变式题
            if "周长" in q_type:
                return "如果长和宽都增加2厘米，周长会增加多少？"
            elif "面积" in q_type:
                return "如果长不变，宽变成原来的2倍，面积会怎样变化？"
            elif "分数" in q_type:
                return "如果是1/4加2/4，你会怎么算？"
            else:
                return "这道题你已经掌握了，试试稍微难一点的？"
        else:
            # 如果错误，提供更简单的类似题
            if "周长" in q_type:
                return "我们先从简单的开始，长5厘米、宽3厘米的长方形，周长是多少？"
            elif "面积" in q_type:
                return "我们先试试简单的，长4厘米、宽2厘米的长方形，面积是多少？"
            elif "分数" in q_type:
                return "我们先理解一下，1/2表示什么意思？"
            else:
                return "我们换个简单点的题目试试？"
    
    def get_grade_specific_advice(self, question_analysis):
        """获取三年级专项建议"""
        q_type = question_analysis["question_type"]
        
        advice = {
            "周长问题": "记住：周长是图形一周的长度，公式是(长+宽)×2",
            "面积问题": "面积是图形表面的大小，公式是长×宽，单位是平方单位",
            "分数问题": "分数表示平均分，分母相同才能直接加减",
            "小数问题": "小数点要对齐，计算方法和整数一样",
            "时间问题": "1时=60分，1分=60秒，计算经过时间要细心",
            "单位换算": "记住进率：1米=100厘米，1千米=1000米，1吨=1000千克"
        }
        
        for key, value in advice.items():
            if key in q_type:
                return value
        
        return "认真审题，仔细计算，做完要检查"

# 测试函数
def test_teaching_engine():
    """测试三年级教学引擎"""
    engine = SocraticTeachingEngine()
    
    print(f"测试{engine.grade_level}教学引擎...")
    
    # 测试题目分析
    test_questions = [
        "一个长方形长8厘米，宽5厘米，它的周长是多少厘米？",
        "把一块蛋糕平均分成8份，小明吃了3份，小红吃了2份，他们一共吃了几分之几？",
        "火车8:30出发，10:15到达，行驶了多长时间？",
        "商店有320个苹果，卖出180个，还剩多少个？"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n测试题目{i}: {question}")
        analysis = engine.analyze_question(question)
        print(f"   题目类型: {analysis['question_type']}")
        print(f"   难度: {analysis['difficulty']}")
        print(f"   包含数字: {analysis['numbers']}")
        
        # 测试不同提示级别
        for level in ["L1", "L2", "L3"]:
            engine.current_hint_level = level
            hint = engine.generate_hint(analysis)
            print(f"   {level}级提示: {hint}")
    
    print("\n" + "="*50)
    
    # 测试回答评估
    print("测试回答评估...")
    question = "一个长方形长8厘米，宽5厘米，它的周长是多少厘米？"
    analysis = engine.analyze_question(question)
    
    test_responses = [
        ("26厘米", "26厘米", "完全正确"),
        ("40", "26厘米", "计算错误"),
        ("13厘米", "26厘米", "公式错误")
    ]
    
    for student_answer, correct_answer, description in test_responses:
        print(f"\n测试: {description}")
        print(f"   学生答案: {student_answer}")
        evaluation = engine.evaluate_response(analysis, student_answer, correct_answer)
        print(f"   评估结果: 正确={evaluation['is_correct']}, 错误类型={evaluation['error_type']}")
        print(f"   鼓励话语: {evaluation['encouragement']}")
    
    print("\n" + "="*50)
    print("测试完成！")

if __name__ == "__main__":
    test_teaching_engine()