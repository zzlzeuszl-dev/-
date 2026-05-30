#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
教案自动生成器 v2.0 — 交互式输入，输出带真实表格的 .docx 文件
使用方法：
  python3 教案生成器.py           → 交互式输入
  python3 教案生成器.py --help    → 查看帮助
"""

import sys, os

def main():
    print("=" * 60)
    print("  教案自动生成器 v2.0")
    print("  从知识内容到完整Word教案")
    print("=" * 60)
    print()
    print("本工具分两步使用：")
    print("  第一步：运行本脚本，按提示输入信息")
    print("  第二步：将生成的提示词发给Claude，生成完整教案(.docx)")
    print()
    
    data = {}
    
    def mi(prompt):
        print("\n" + prompt)
        print("(输入END结束):")
        lines = []
        while True:
            line = input()
            if line.strip().upper() == "END":
                break
            lines.append(line)
        return "\n".join(lines)
    
    def gi(prompt, default=""):
        d = " [" + default + "]" if default else ""
        val = input(prompt + d + ": ").strip()
        return val if val else default

    print("\n" + "=" * 60)
    print("【基础信息】")
    print("=" * 60)
    data["chapter"] = gi("教学主题（如：第十二章 建设社会主义生态文明）")
    data["teacher"] = gi("任课教师")
    data["cls"] = gi("授课班级", "24级舞教123班、24级舞表音表12班、24级艺设12班、24级视传34班")
    data["term"] = gi("学年学期", "2025-2026学年第2学期")
    
    print("\n" + "=" * 60)
    print("【教学内容分析】")
    print("=" * 60)
    data["analysis"] = gi("本章在课程中的位置、核心问题和逻辑线索")
    
    print("\n" + "=" * 60)
    print("【学情分析（4个维度）】")
    print("=" * 60)
    data["knowledge_base"] = gi("知识基础")
    data["cognition"] = gi("认知能力")
    data["learning_style"] = gi("学习特点")
    data["major"] = gi("专业特性")
    
    print("\n" + "=" * 60)
    print("【教学目标】")
    print("=" * 60)
    data["quality_goal"] = mi("素质目标（每行一条）")
    data["knowledge_goal"] = mi("知识目标（每行一条）")
    data["ability_goal"] = mi("能力目标（每行一条）")
    
    print("\n" + "=" * 60)
    print("【重难点】")
    print("=" * 60)
    data["key_content"] = gi("教学重点 - 内容描述")
    data["key_solution"] = gi("教学重点 - 解决途径")
    data["hard_content"] = gi("教学难点 - 内容描述")
    data["hard_solution"] = gi("教学难点 - 解决途径")
    
    print("\n" + "=" * 60)
    print("【核心知识内容与素材】（最重要！）")
    print("=" * 60)
    data["core"] = mi("请输入本章各节知识内容和教学素材（越详细越好）")
    
    print("\n" + "=" * 60)
    print("【课程导入素材】")
    print("=" * 60)
    data["intro"] = mi("导入要用的视频、时政案例、设问等")
    
    print("\n" + "=" * 60)
    print("【课后作业】")
    print("=" * 60)
    data["homework"] = gi("课后作业（理论+实践）")
    
    # Build prompt
    prompt = """请根据以下信息，生成一份"习近平新时代中国特色社会主义思想概论"课程的完整教案。

要求输出为 python-docx 代码，生成一个包含真实Word表格的 .docx 文件。

══════════════════════════════
用户输入信息
══════════════════════════════

教学主题：""" + data["chapter"] + """
任课教师：""" + data["teacher"] + """
授课班级：""" + data["cls"] + """
学年学期：""" + data["term"] + """
教学内容分析：""" + data["analysis"] + """

学情分析：
- 知识基础：""" + data["knowledge_base"] + """
- 认知能力：""" + data["cognition"] + """
- 学习特点：""" + data["learning_style"] + """
- 专业特性：""" + data["major"] + """

教学目标：
素质目标：
""" + data["quality_goal"] + """

知识目标：
""" + data["knowledge_goal"] + """

能力目标：
""" + data["ability_goal"] + """

重难点：
教学重点-内容描述：""" + data["key_content"] + """
教学重点-解决途径：""" + data["key_solution"] + """
教学难点-内容描述：""" + data["hard_content"] + """
教学难点-解决途径：""" + data["hard_solution"] + """

核心知识内容与素材：
""" + data["core"] + """

导入素材：""" + data["intro"] + """
课后作业：""" + data["homework"] + """

══════════════════════════════
格式要求
══════════════════════════════

请生成 python-docx 代码来创建教案，要求：

一、教学分析部分：
- 8项基础信息用2列表格
- 教学内容分析、学情分析(4维度)、教学目标(3维度)用正文段落
- 重难点用3列表格（| 空 | 内容描述 | 解决途径 |）
- 教学板书用层级结构正文
- 教学方法、资源设备用正文

二、教学实施部分（核心）：
- 使用5列表格：教学环节 | 教学内容 | 教师活动 | 学生活动 | 设计意图
- 必须包含7个部分：
  1. 课前
  2. 第一环节"探"：探入情境、形成氛围（课程导入）
  3. 第二环节"研"：学理初研、任务驱动（新课讲授，逐节逐知识点展开）
  4. 第三环节"悟"：学理升华、新知感悟（总结升华）
  5. 第四环节"展"：学理内化、成果展示（布置作业）
  6. 第五环节"行"：全课总结、行为导向（全局总结1段话）

三、教学反思：
- 教学效果和不足与改进，用正文段落

写作规范：
1. 知识点写梗概（方便二次备课），教师活动和学生活动要具体详细
2. 每个知识点的教/学/设计意图要逻辑对应
3. 体现艺术专业学生特点
4. 五环节必须完整，不可省略
5. 最终输出为可直接运行的 python-docx 代码，保存为 .docx 文件
6. 文件名格式：第X章教案_主题.docx
"""

    chapter_safe = data["chapter"].replace(" ", "_").replace("/", "_")[:30]
    out = "/tmp/教案提示词_" + chapter_safe + ".txt"
    with open(out, 'w', encoding='utf-8') as f:
        f.write(prompt)
    
    print("\n" + "=" * 60)
    print("提示词已保存到: " + out)
    print("")
    print("下一步: 将提示词内容发给Claude，说出具体要求（如知识点写梗概,")
    print("素材选择性使用），Claude会生成可直接运行的python-docx代码，")
    print("输出带真实表格的Word文档(.docx)。")
    print("=" * 60)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("--help", "-h"):
        print("用法：python3 教案生成器.py")
        print("交互式输入教案信息，生成标准化提示词。")
        print("将提示词发给Claude即可生成完整教案(.docx)。")
    else:
        main()
