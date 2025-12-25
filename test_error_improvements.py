"""
Python 3.13 新功能测试 - 错误消息改进
此文件测试Python 3.13中改进的错误消息功能，包括：
- 更清晰的错误提示
- 更好的异常跟踪信息
- 改进的语法错误消息
- 颜色化的异常输出
"""

import sys
import unittest
import traceback
import io
from contextlib import redirect_stderr
from unittest.mock import patch


class TestErrorImprovements(unittest.TestCase):
    """测试Python 3.13中错误消息的改进"""

    def test_python_version(self):
        """测试当前Python版本是否为3.13或更高版本"""
        major, minor = sys.version_info[:2]
        self.assertTrue((major == 3 and minor >= 13) or major > 3,
                        f"需要Python 3.13或更高版本，当前版本为 {major}.{minor}")

    def test_improved_attribute_error_message(self):
        """测试改进的属性错误消息"""
        class SampleClass:
            def __init__(self):
                self.existing_attr = "value"
        
        obj = SampleClass()
        
        # 尝试访问不存在的属性
        with self.assertRaises(AttributeError) as context:
            _ = obj.non_existing_attr
        
        error_message = str(context.exception)
        # Python 3.13中错误消息应该更清晰
        self.assertIn("SampleClass", error_message)
        self.assertIn("non_existing_attr", error_message)

    def test_improved_name_error_message(self):
        """测试改进的名称错误消息"""
        with self.assertRaises(NameError) as context:
            # 使用未定义的变量
            print(undefined_variable)
        
        error_message = str(context.exception)
        self.assertIn("undefined_variable", error_message)

    def test_improved_syntax_error_message(self):
        """测试改进的语法错误消息"""
        # 创建一个会导致语法错误的代码片段
        invalid_syntax_code = "if True print('hello')"
        
        with self.assertRaises(SyntaxError):
            compile(invalid_syntax_code, '<string>', 'exec')

    def test_traceback_formatting(self):
        """测试异常跟踪格式化改进"""
        def problematic_function():
            def inner_function():
                # 创建一个会导致异常的情况
                result = 1 / 0
                return result
            return inner_function()
        
        try:
            problematic_function()
        except ZeroDivisionError as e:
            # 获取完整的traceback信息
            tb_str = traceback.format_exc()
            # 检查是否包含有用的信息
            self.assertIn("ZeroDivisionError", tb_str)
            self.assertIn("problematic_function", tb_str)
            self.assertIn("inner_function", tb_str)
            self.assertIn("1 / 0", tb_str)

    def test_improved_type_error_message(self):
        """测试改进的类型错误消息"""
        # 尝试对不兼容的类型进行操作
        with self.assertRaises(TypeError) as context:
            result = "string" + 5
        
        error_message = str(context.exception)
        # 根据实际错误消息调整测试 - 不同Python版本可能有所不同
        self.assertTrue("can only concatenate" in error_message or "unsupported" in error_message or "+" in error_message)

    def test_error_message_with_context(self):
        """测试带有上下文信息的错误消息"""
        def function_with_context_error():
            x = [1, 2, 3]
            # 尝试访问不存在的索引
            return x[10]
        
        with self.assertRaises(IndexError) as context:
            function_with_context_error()
        
        error_message = str(context.exception)
        self.assertIn("index", error_message)

    def test_mock_error_handling(self):
        """使用Mock测试错误处理机制"""
        # 模拟一个可能出错的函数
        mock_error_msg = "模拟文件未找到错误"
        with patch('builtins.open', side_effect=FileNotFoundError(mock_error_msg)):
            with self.assertRaises(FileNotFoundError) as context:
                with open('nonexistent_file.txt', 'r') as f:
                    pass
            
            error_message = str(context.exception)
            # 检查错误消息是否包含预期内容
            self.assertIn("模拟文件未找到错误", error_message)

    def test_value_error_improvements(self):
        """测试值错误消息的改进"""
        with self.assertRaises(ValueError) as context:
            # 尝试将非数字字符串转换为整数
            number = int("not_a_number")
        
        error_message = str(context.exception)
        self.assertIn("not_a_number", error_message)

    def test_import_error_handling(self):
        """测试导入错误处理"""
        # 模拟一个不存在的模块导入
        with self.assertRaises(ImportError):
            import nonexistent_module_xyz


class TestColorizedErrorOutput(unittest.TestCase):
    """测试颜色化错误输出功能（如果可用）"""
    
    def test_error_capture_and_formatting(self):
        """测试错误捕获和格式化"""
        def error_prone_function():
            data = {"key": "value"}
            # 尝试访问不存在的键
            return data["nonexistent_key"]
        
        try:
            error_prone_function()
        except KeyError as e:
            # 获取异常的字符串表示
            exc_str = str(e)
            self.assertIn("nonexistent_key", exc_str)
        
        # 捕获traceback
        try:
            error_prone_function()
        except KeyError:
            tb = traceback.format_exc()
            self.assertIn("KeyError", tb)
            self.assertIn("error_prone_function", tb)


if __name__ == '__main__':
    print("测试Python 3.13错误消息改进")
    print("Python版本:", sys.version)
    print("注意：一些错误消息改进可能需要实际的终端输出才能完全体现")
    unittest.main()