import matplotlib.pyplot as plt
import tcp_cwnd  # nhớ đổi tên file tcp_cwnd(1).py thành tcp_cwnd.py nếu chưa đổi

KICH_BAN = [
    ("Chỉ 3 ACK trùng", {8: "3ack", 14: "3ack"}, 8),
    ("Chỉ timeout", {8: "timeout", 14: "timeout"}, 8),
    ("Không mất gói", {}, 8),
    ("ssthresh đầu = 32", {8: "3ack", 14: "timeout"}, 32),
]


def mo_phong_an_toan(thuat_toan, ssthresh, su_kien_map):
    # Nếu mo_phong hỗ trợ tham số su_kien thì truyền trực tiếp; fallback sang gán tạm nếu bản cũ
    try:
        return tcp_cwnd.mo_phong(thuat_toan, ssthresh, su_kien=su_kien_map)
    except TypeError:
        ban_dau = tcp_cwnd.SU_KIEN
        tcp_cwnd.SU_KIEN = su_kien_map
        try:
            return tcp_cwnd.mo_phong(thuat_toan, ssthresh)
        finally:
            tcp_cwnd.SU_KIEN = ban_dau


def main():
    x = range(1, tcp_cwnd.SO_VONG + 1)
    fig, cac_o = plt.subplots(2, 2, figsize=(11, 8))

    for o, (ten, su_kien, nguong) in zip(cac_o.flat, KICH_BAN):
        for thuat_toan, kieu in (("tahoe", "o-"), ("reno", "s--")):
            ls = mo_phong_an_toan(thuat_toan, nguong, su_kien)
            print(f"{ten} | {thuat_toan}: tổng = {sum(ls)}")
            o.plot(x, ls, kieu, label=thuat_toan.title())

        o.set_title(ten)
        o.set_xlabel("RTT")
        o.set_ylabel("cwnd (MSS)")
        o.grid(True)
        o.legend()

    plt.tight_layout()
    plt.savefig("other_case.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
