import matplotlib.pyplot as plt
import tcp_cwnd   # tcp_cwnd.py phải nằm cùng thư mục

KICH_BAN = [
    ("Chỉ 3 ACK trùng", {8: "3ack", 14: "3ack"}, 8),
    ("Chỉ timeout", {8: "timeout", 14: "timeout"}, 8),
    ("Không mất gói", {}, 8),
    ("ssthresh đầu = 32", {8: "3ack", 14: "timeout"}, 32),
]

x = range(1, tcp_cwnd.SO_VONG + 1)
fig, cac_o = plt.subplots(2, 2, figsize=(11, 8))
for o, (ten, su_kien, nguong) in zip(cac_o.flat, KICH_BAN):
    tcp_cwnd.SU_KIEN = su_kien
    for thuat_toan, kieu in (("tahoe", "o-"), ("reno", "s--")):
        ls = tcp_cwnd.mo_phong(thuat_toan, nguong)
        print(f"{ten} | {thuat_toan}: tổng = {sum(ls)}")
        o.plot(x, ls, kieu, label=thuat_toan.title())
    o.set_title(ten)
    o.set_xlabel("RTT")
    o.set_ylabel("cwnd (MSS)")
    o.grid(True)
    o.legend()
plt.tight_layout()
plt.savefig("other_case.png", dpi=150)
