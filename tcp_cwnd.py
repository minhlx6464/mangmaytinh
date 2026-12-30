import matplotlib.pyplot as plt

SU_KIEN = {8: "3ack", 14: "timeout"}   # vòng RTT xảy ra mất gói
SO_VONG = 20

def mo_phong(thuat_toan, ssthresh=8):
    cwnd, lich_su = 1, []              # đơn vị: MSS
    for rtt in range(1, SO_VONG + 1):
        lich_su.append(cwnd)
        su_kien = SU_KIEN.get(rtt)
        if su_kien:
            ssthresh = max(cwnd // 2, 2)
            if su_kien == "3ack" and thuat_toan == "reno":
                cwnd = ssthresh + 3    # fast recovery (rút gọn)
            else:
                cwnd = 1               # quay lại slow start
        elif cwnd < ssthresh:
            cwnd = min(cwnd * 2, ssthresh)   # slow start
        else:
            cwnd += 1                  # congestion avoidance
    return lich_su

if __name__ == "__main__":
    x = range(1, SO_VONG + 1)
    for ten, kieu in (("tahoe", "o-"), ("reno", "s--")):
        ls = mo_phong(ten)
        print(ten, ls)
        plt.plot(x, ls, kieu, label=ten.title())
    plt.xlabel("Vòng truyền (RTT)")
    plt.ylabel("cwnd (MSS)")
    plt.xticks(x)
    plt.grid(True)
    plt.legend()
    plt.savefig("cwnd.png", dpi=150)
