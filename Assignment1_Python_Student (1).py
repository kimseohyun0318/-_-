# 통계학입문 과제 1 — 정규분포 (Python 학생용)
# 이름: _김서현_________  학번: _2026121046_________
# 목표: 정규분포의 표준화, 확률, 분위수, 확률밀도 그래프를 계산함
# 실행 전: pip install numpy scipy matplotlib

import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

mu = 70
sigma = 10

score = 85
z_score = (score - mu) / sigma

p_above_80 = stats.norm.sf(80, loc=mu, scale=sigma)

p_60_to_80 = stats.norm.cdf(80, loc=mu, scale=sigma) - stats.norm.cdf(60, loc=mu, scale=sigma)

cutoff_top_5 = stats.norm.ppf(0.95, loc=mu, scale=sigma)

print('2. Z-score:', z_score)
print('3. P(X >= 80):', p_above_80)
print('4. P(60 <= X <= 80):', p_60_to_80)
print('5. 상위 5% 기준점:', cutoff_top_5)

x = np.linspace(40, 100, 400)
y = stats.norm.pdf(x, loc=mu, scale=sigma)
plt.plot(x, y, label='Normal density')
plt.axvline(mu, linestyle='--', label='Mean = 70')
plt.title('Exam scores: Normal distribution')
plt.xlabel('Score')
plt.ylabel('Density')
plt.legend()
plt.grid(alpha=0.3)
plt.show()

# [서술] 위 결과가 뜻하는 바를 2~3문장으로 작성할 것
# 답: 85점은 평균보다 표준편차 1.5배 높은 위치(Z = 1.5)로 상당히 높은 점수이다.
#     80점 이상을 받을 확률은 약 15.9%이고, 60~80점 구간(평균 ± 1표준편차)에 약 68.3%의 학생이 속한다.
#     상위 5%에 들려면 약 86.45점 이상이 필요하며, 이는 그래프의 오른쪽 꼬리 면적이 5%가 되는 지점이다.
