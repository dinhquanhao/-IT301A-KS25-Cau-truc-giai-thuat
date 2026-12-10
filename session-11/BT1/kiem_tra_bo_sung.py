"""Bộ kiểm thử độc lập, không thay thế kiem_tra.py chính thức của đề."""
import subprocess
import sys
import unittest
from pathlib import Path
from soan_tin import ArrayStack, Draft, type_word, delete_word, undo, redo


class TestDraft(unittest.TestCase):
    def test_stack(self):
        s = ArrayStack()
        self.assertTrue(s.is_empty())
        for method in (s.pop, s.peek):
            with self.assertRaisesRegex(IndexError, '^ngăn xếp rỗng$'):
                method()
        for item in (1, 2, 3):
            s.push(item)
        self.assertEqual((s.peek(), s.peek(), s.size()), (3, 3, 3))
        self.assertEqual([s.pop() for _ in range(3)], [3, 2, 1])
        self.assertTrue(s.is_empty())

    def test_type_delete(self):
        d = Draft()
        self.assertEqual(type_word(d, '  Chào  '), 'Chào')
        self.assertEqual(type_word(d, 'a'*20), 'a'*20)
        for bad in ('', ' ', 'hai từ', 'a\tb', 'a'*21):
            with self.assertRaisesRegex(ValueError, '^Mỗi lần gõ một từ, 1 đến 20 ký tự$'):
                type_word(d, bad)
        self.assertEqual(d.undo_stack.size(), 2)
        self.assertEqual(delete_word(d), 'a'*20)
        self.assertEqual(delete_word(d), 'Chào')
        with self.assertRaisesRegex(ValueError, '^Tin nhắn đang trống$'):
            delete_word(d)
        self.assertEqual(d.text(), '(trống)')

    def test_undo_redo(self):
        d = Draft()
        for word in ('Chào', 'anh', 'Hùng'):
            type_word(d, word)
        delete_word(d)
        self.assertEqual(undo(d), ('xóa', 'Hùng'))
        self.assertEqual(d.text(), 'Chào anh Hùng')
        self.assertEqual(undo(d), ('gõ', 'Hùng'))
        self.assertEqual(redo(d), ('gõ', 'Hùng'))
        self.assertEqual(redo(d), ('xóa', 'Hùng'))
        undo(d)
        undo(d)
        type_word(d, 'chị')
        with self.assertRaisesRegex(ValueError, '^Không có thao tác để làm lại$'):
            redo(d)
        self.assertEqual(d.text(), 'Chào anh chị')
        for _ in range(3):
            undo(d)
        self.assertEqual(d.text(), '(trống)')
        with self.assertRaisesRegex(ValueError, '^Không có thao tác để hoàn tác$'):
            undo(d)
        # Lỗi không được xóa lịch sử Redo.
        with self.assertRaises(ValueError):
            delete_word(d)
        with self.assertRaises(ValueError):
            type_word(d, 'hai từ')
        self.assertEqual(redo(d), ('gõ', 'Chào'))
        self.assertEqual(redo(d), ('gõ', 'anh'))
        delete_word(d)
        self.assertTrue(d.redo_stack.is_empty())

    def test_cli(self):
        commands = ['1', '3', '2', 'Lan', '4', '4', '5', '2', 'ơi', '5', '2', 'hai từ'] + ['4']*6 + ['5', 'x', '6']
        result = subprocess.run([sys.executable, 'main.py'], cwd=Path(__file__).parent,
                                input='\n'.join(commands)+'\n', capture_output=True,
                                encoding='utf-8', timeout=10, env={**__import__('os').environ, 'PYTHONIOENCODING':'utf-8'})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        expected = [
            'Tin nhắn: Chào anh Hùng',
            'Đã xóa "Hùng". Tin nhắn: Chào anh',
            'Tin nhắn: Chào anh Lan',
            'Đã hoàn tác (gõ "Lan"). Tin nhắn: Chào anh',
            'Đã hoàn tác (xóa "Hùng"). Tin nhắn: Chào anh Hùng',
            'Đã làm lại (xóa "Hùng"). Tin nhắn: Chào anh',
            'Tin nhắn: Chào anh ơi', 'Lỗi: Không có thao tác để làm lại',
            'Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự',
            'Đã hoàn tác (gõ "ơi"). Tin nhắn: Chào anh',
            'Đã hoàn tác (gõ "Chào"). Tin nhắn: (trống)',
            'Lỗi: Không có thao tác để hoàn tác',
            'Đã làm lại (gõ "Chào"). Tin nhắn: Chào',
            'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.',
            'Đã lưu bản nháp. Tạm biệt!'
        ]
        position = 0
        for message in expected:
            found = result.stdout.find(message, position)
            self.assertGreaterEqual(found, 0, message)
            position = found + len(message)


if __name__ == '__main__':
    unittest.main(verbosity=2)
