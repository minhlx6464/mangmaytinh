import matplotlib.pyplot as plt

SU_KIEN = {3: "3ack", 14: "timeout"}  # khớp với câu hỏi của bạn; chỉnh lại nếu cần
SO_VONG = 20

def mo_phong(thuat_toan, ssthresh=8):
    cwnd, lich_su = 1, []
    dang_fast_recovery = False

    for rtt in range(1, SO_VONG + 1):
        lich_su.append(cwnd)
        su_kien = SU_KIEN.get(rtt)

        if su_kien == "timeout":
            ssthresh = max(cwnd // 2, 2)
            cwnd = 1
            dang_fast_recovery = False
        elif su_kien == "3ack":
            ssthresh = max(cwnd // 2, 2)
            if thuat_toan == "reno":
                # Tránh tăng vọt khi cwnd đang nhỏ ở các vòng đầu
                cwnd = min(cwnd, ssthresh + 3)
                dang_fast_recovery = True
            else:
                cwnd = 1
                dang_fast_recovery = False
        else:
            if dang_fast_recovery:
                cwnd = ssthresh
                dang_fast_recovery = False
            elif cwnd < ssthresh:
                cwnd = min(cwnd * 2, ssthresh)
            else:
                cwnd += 1
    return lich_su
