"""
Python 3.13 新功能测试 - locals()函数改进
此文件测试Python 3.13中对locals()函数的改进，包括：
- 允许修改返回的映射
- 为调试器提供更可靠的本地变量更新机制
- 在并发执行期间更可靠地更新局部变量
"""

import sys
import unittest
from unittest.mock import patch, MagicMock


class TestLocalsEnhancement(unittest.TestCase):
    """测试Python 3.13中locals()函数的改进"""

    def test_python_version(self):
        """测试当前Python版本是否为3.13或更高版本"""
        major, minor = sys.version_info[:2]
        self.assertTrue((major == 3 and minor >= 13) or major > 3,
                        f"需要Python 3.13或更高版本，当前版本为 {major}.{minor}")

    def test_locals_returns_dict(self):
        """测试locals()返回字典类型"""
        def test_function():
            a = 1
            b = 2
            local_vars = locals()
            self.assertIsInstance(local_vars, dict)
            self.assertIn('a', local_vars)
            self.assertIn('b', local_vars)
            return local_vars
        
        result = test_function()
        self.assertEqual(result['a'], 1)
        self.assertEqual(result['b'], 2)

    def test_locals_modification_semantics(self):
        """测试locals()映射修改的语义 - Python 3.13中定义了明确的语义"""
        def test_function():
            x = 10
            y = 20
            
            # 获取locals映射
            local_dict = locals()
            
            # 在Python 3.13中，对locals()返回值的修改有明确定义的语义
            self.assertIsInstance(local_dict, dict)
            self.assertIn('x', local_dict)
            self.assertIn('y', local_dict)
            self.assertEqual(local_dict['x'], 10)
            self.assertEqual(local_dict['y'], 20)
            
            # 测试是否可以修改映射
            local_dict['z'] = 30  # 添加新变量
            local_dict['x'] = 15  # 修改现有变量
            
            # 验证映射已更新
            self.assertIn('z', local_dict)
            self.assertEqual(local_dict['z'], 30)
            self.assertEqual(local_dict['x'], 15)
            
            return local_dict
        
        result = test_function()
        # 验证修改后的值
        self.assertEqual(result['x'], 15)
        self.assertEqual(result['z'], 30)

    def test_locals_in_debugging_context(self):
        """测试locals()在调试上下文中的行为改进"""
        def sample_function_for_debugging():
            var1 = "debug_value_1"
            var2 = "debug_value_2"
            
            # 模拟调试器获取locals
            local_variables = locals()
            
            # 验证调试器可以访问所有局部变量
            expected_vars = ['var1', 'var2']
            for var in expected_vars:
                self.assertIn(var, local_variables)
            
            # 测试修改行为（模拟调试器可能的操作）
            local_variables['new_var'] = "added_by_debugger"
            self.assertIn('new_var', local_variables)
            self.assertEqual(local_variables['new_var'], "added_by_debugger")
            
            return local_variables
        
        result = sample_function_for_debugging()
        self.assertIn('new_var', result)
        self.assertEqual(result['new_var'], "added_by_debugger")

    def test_locals_concurrent_execution_simulation(self):
        """模拟并发执行环境中的locals()行为"""
        def function_with_locals():
            counter = 0
            name = "test"
            data = [1, 2, 3]
            
            # 获取当前局部变量
            local_state = locals()
            
            # 验证所有变量都存在
            self.assertIn('counter', local_state)
            self.assertIn('name', local_state)
            self.assertIn('data', local_state)
            
            # 验证值正确
            self.assertEqual(local_state['counter'], 0)
            self.assertEqual(local_state['name'], "test")
            self.assertEqual(local_state['data'], [1, 2, 3])
            
            # 模拟调试器更新变量（并发执行时可能的操作）
            local_state['counter'] = 5
            local_state['name'] = "updated"
            
            # 返回更新后的状态
            return locals()
        
        result = function_with_locals()
        # 验证在函数执行结束时，locals()仍然包含所有变量
        self.assertIn('counter', result)
        self.assertIn('name', result)
        self.assertIn('data', result)

    def test_locals_with_mock_debugger(self):
        """使用Mock测试调试器与locals()的交互"""
        # 创建一个模拟调试器，测试它如何与locals()交互
        class MockDebugger:
            def __init__(self):
                self.captured_locals = {}
            
            def capture_locals(self, frame_locals):
                """捕获当前帧的局部变量"""
                self.captured_locals = frame_locals.copy()
                return self.captured_locals
            
            def modify_local(self, var_name, new_value):
                """修改局部变量的值"""
                self.captured_locals[var_name] = new_value
                return self.captured_locals
        
        def test_function_with_debugger_interaction():
            original_value = "original"
            number = 42
            items = ["a", "b", "c"]
            
            # 创建模拟调试器
            debugger = MockDebugger()
            
            # 获取当前locals
            current_locals = locals()
            
            # 验证调试器可以正确捕获locals
            captured = debugger.capture_locals(current_locals)
            self.assertIn('original_value', captured)
            self.assertIn('number', captured)
            self.assertIn('items', captured)
            
            # 测试调试器修改变量
            debugger.modify_local('original_value', 'modified_by_debugger')
            self.assertEqual(debugger.captured_locals['original_value'], 'modified_by_debugger')
            
            return current_locals, debugger.captured_locals
        
        original_locals, debugger_locals = test_function_with_debugger_interaction()
        
        # 验证原始locals未被调试器修改影响
        self.assertIn('original_value', original_locals)
        # 注意：在实际调试场景中，修改locals的行为可能因Python版本而异
        # 这里主要测试locals()函数的可用性和基本功能


if __name__ == '__main__':
    print("测试Python 3.13 locals()函数改进")
    print("Python版本:", sys.version)
    unittest.main()