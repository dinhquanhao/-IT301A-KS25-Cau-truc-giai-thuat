import re


def make_visits():
    return [('BS101','08:00','BN2001'), ('BS101','09:30','BN2005'), ('BS104','08:30','BN2002'), ('BS104','10:00','BN2006'), ('BS104','14:00','BN2009'), ('BS108','07:30','BN2003'), ('BS112','08:00','BN2004'), ('BS112','13:30','BN2008')]


def check_time(time):
    return bool(re.fullmatch(r'[0-9]{2}:[0-5][0-9]', time)) and '07:00' <= time <= '17:00'


def doctor_code(code):
    code = code.strip().upper()
    if not re.fullmatch(r'BS[0-9]{3}', code):
        raise ValueError('Mã bác sĩ phải có dạng BS và 3 chữ số')
    return code


def first_position(visits, doctor):
    doctor = doctor.upper()
    lo, hi = 0, len(visits)
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] >= doctor:
            hi = mid
        else:
            lo = mid + 1
    return lo


def after_last(visits, doctor):
    doctor = doctor.upper()
    lo, hi = 0, len(visits)
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][0] > doctor:
            hi = mid
        else:
            lo = mid + 1
    return lo


def lookup_visits(visits, doctor):
    doctor = doctor_code(doctor)
    return first_position(visits, doctor), after_last(visits, doctor)


def add_visit(visits, doctor, time, patient):
    doctor = doctor_code(doctor)
    patient = patient.strip().upper()
    if not re.fullmatch(r'BN[0-9]{4}', patient):
        raise ValueError('Mã bệnh nhân phải có dạng BN và 4 chữ số')
    if not check_time(time):
        raise ValueError('Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00')
    lo, hi = lookup_visits(visits, doctor)
    end = hi
    # Tìm giờ đầu tiên không nhỏ hơn giờ mới trong nhóm bác sĩ.
    while lo < hi:
        mid = (lo + hi) // 2
        if visits[mid][1] >= time:
            hi = mid
        else:
            lo = mid + 1
    if lo < end and visits[lo][1] == time:
        raise ValueError(f'Bác sĩ {doctor} đã có lịch lúc {time}')
    visits.insert(lo, (doctor, time, patient))
    return lo
