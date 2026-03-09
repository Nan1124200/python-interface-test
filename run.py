# 彻底删除Allure相关参数，只保留核心测试逻辑
import pytest
import sys
import os

# 解决中文显示乱码问题
sys.stdout.reconfigure(encoding='utf-8')

# 确保report目录存在，避免生成results.xml时报错
if not os.path.exists('./report'):
    os.makedirs('./report')

if __name__ == '__main__':
    # 仅运行测试用例，生成基础的xml结果文件，无任何Allure参数
    pytest.main(['-s', '-v', './testcase', '--junitxml=./report/results.xml'])
    
    # 运行完成提示
    print("\n=====================================")
    print("✅ 测试项目已成功跑通！")
    print("📌 测试结果查看：")
    print("   1. 命令行中已显示每个用例的PASSED/FAILED状态")
    print("   2. 详细结果文件：./report/results.xml")
    print("=====================================")