def clean_codes(codes):
    # Chuẩn hóa mã, bỏ mã rỗng và trùng, giữ thứ tự xuất hiện lần đầu.
    seen = set()
    result = []
    for code in codes:
        code = code.strip().upper()
        if code and code not in seen:
            seen.add(code)
            result.append(code)
    return result


def new_codes(existing, incoming):
    # Dùng set để tra cứu mã cũ trung bình O(1).
    old = set(clean_codes(existing))
    return [code for code in clean_codes(incoming) if code not in old]


batch = ["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]
print("Sau khi làm sạch:", clean_codes(batch))
print("Mã mới:", new_codes(["GIAM20", "sanbay"], ["SANBAY", "DEMMUA", "giam20", "DEMMUA", "MUAXUAN"]))
old = ["M%06d" % i for i in range(60000)]
incoming = ["M%06d" % i for i in range(30000, 90000)]
print("Đợt lớn:", len(new_codes(old, incoming)), "mã mới")
