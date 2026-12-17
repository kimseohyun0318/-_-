# 통계학입문 과제 2 — 단측 Z-가설검정 (Python 학생용)
# 이름: _김서현_  학번: _2026121046_
# 목표: Z-검정, 임계값, p-value, if/else 판단, 기각역 그래프를 작성함
# 실행 전: pip install numpy scipy matplotlib

import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# [상황] 음료의 공칭 평균 용량은 500mL임.
# 36개 표본의 평균은 496mL이며, 모표준편차는 12mL로 알려져 있음.
# 실제 평균이 500mL보다 작은지 유의수준 5%에서 검정함.
# 주의: 모표준편차가 알려졌으므로 단일표본 Z-검정을 사용함.

# 문제 1. 가설
# H0: mu = 500 (음료의 실제 평균 용량은 500mL이다)
# H1: mu < 500 (음료의 실제 평균 용량은 500mL보다 작다)

mu_0 = 500
x_bar = 496
sigma = 12
n = 36
alpha = 0.05

# 문제 2. 표준오차
standard_error = sigma / np.sqrt(n)               # 2.0

# 문제 3. Z-검정통계량
z_stat = (x_bar - mu_0) / standard_error          # -2.0

# 문제 4. 왼쪽 단측검정 임계값
critical_z = stats.norm.ppf(alpha)                # ≈ -1.645

# 문제 5. 왼쪽 단측검정 p-value
p_value = stats.norm.cdf(z_stat)                  # ≈ 0.0228

print('2. 표준오차:', standard_error)
print('3. Z-검정통계량:', z_stat)
print('4. 임계값:', critical_z)
print('5. p-value:', p_value)

# 문제 6. 결론
if p_value is not None:
    if p_value < alpha:
        print('귀무가설을 기각함')
    else:
        print('귀무가설을 기각하지 못함')

# 문제 7. 시각화
if z_stat is not None and critical_z is not None:
    x = np.linspace(-4, 4, 500)
    y = stats.norm.pdf(x)
    plt.plot(x, y, label='Standard normal density')
    rejection_x = x[x <= critical_z]
    rejection_y = stats.norm.pdf(rejection_x)
    plt.fill_between(rejection_x, rejection_y, alpha=0.3, label='Rejection region')
    plt.axvline(critical_z, linestyle='--', label='Critical Z')
    plt.axvline(z_stat, linestyle=':', label='Observed Z')
    plt.title('Left-tailed Z test (alpha = 0.05)')
    plt.xlabel('Z')
    plt.ylabel('Density')
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()

# 문제 8. 결과의 의미
# 답: 36개를 조사한 평균이 496mL로 500mL보다 적었고, 이 차이가 우연히 생길 확률은 약 2.3%로
#     기준인 5%보다 낮다. 따라서 이 음료의 실제 평균 용량이 500mL보다 적다고 볼 근거가 충분하다.
#     다만 이는 평균에 대한 결론이며, 모든 제품이 500mL보다 적다는 뜻은 아니다.
