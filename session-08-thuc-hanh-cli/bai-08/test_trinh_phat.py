import importlib.util
from pathlib import Path


def load_module():
    # Đọc lớp từ tệp bài làm, không phụ thuộc thư mục gọi pytest.
    spec = importlib.util.spec_from_file_location(
        "trinh_phat", Path(__file__).with_name("trinh_phat.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_empty_player():
    player = load_module().Player()
    assert player.play_first() == "Danh sách phát đang trống."
    assert player.current is None


def test_buttons_before_playing():
    player = load_module().Player()
    player.add_last("ZM001")
    assert player.next_song() == "Chưa phát bài nào."
    assert player.prev_song() == "Chưa phát bài nào."
    assert player.current is None


def test_move_both_directions():
    player = load_module().Player()
    for code in ("ZM001", "ZM002", "ZM003"):
        player.add_last(code)
    assert player.play_first() == "Đang phát: ZM001"
    assert player.next_song() == "Đang phát: ZM002"
    assert player.next_song() == "Đang phát: ZM003"
    assert player.prev_song() == "Đang phát: ZM002"
    assert player.prev_song() == "Đang phát: ZM001"


def test_first_boundary_keeps_current():
    player = load_module().Player()
    player.add_last("ZM001")
    assert player.play_first() == "Đang phát: ZM001"
    node = player.current
    assert player.prev_song() == "Đã ở bài đầu, không thể lùi."
    assert player.current is node


def test_last_boundary_keeps_current():
    player = load_module().Player()
    player.add_last("ZM001")
    player.add_last("ZM002")
    player.play_first()
    player.next_song()
    node = player.current
    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.next_song() == "Đã ở bài cuối, không thể chuyển tiếp."
    assert player.current is node
