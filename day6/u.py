# gugu_modul.py

#ef v_gugudan():
    for i in range(2, 10):      # 2단 ~ 9단
  세로형 구구단
d       print(f"\n[{i}단]")
        for j in range(1, 10):  # 1~9
            print(f"{i} x {j} = {i*j}")


# 가로형 구구단
def h_gugudan():
    for i in range(1, 10):      # 1~9
        for j in range(2, 10):  # 2단 ~ 9단
            print(f"{j}x{i}={j*i}", end="\t")
        print()  # 줄바꿈