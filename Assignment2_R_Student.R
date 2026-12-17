# 통계학입문 과제 2 — 단측 Z-가설검정 (R 학생용)
# 이름: _김서현_________  학번: _2026121046_________
# 목표: Z-검정, 임계값, p-value, if/else 판단, 기각역 그래프를 작성함
# base R만 사용함

# [상황] 음료의 공칭 평균 용량은 500mL임.
# 36개 표본의 평균은 496mL이며, 모표준편차는 12mL로 알려져 있음.
# 실제 평균이 500mL보다 작은지 유의수준 5%에서 검정함.

# 문제 1. 가설
# H0: mu = 500 (음료의 실제 평균 용량은 500mL이다)
# H1: mu < 500 (음료의 실제 평균 용량은 500mL보다 작다)

mu_0 <- 500
x_bar <- 496
sigma <- 12
n <- 36
alpha <- 0.05

# 문제 2. 표준오차
standard_error <- sigma / sqrt(n)            # 2

# 문제 3. Z-검정통계량
z_stat <- (x_bar - mu_0) / standard_error    # -2

# 문제 4. 왼쪽 단측검정 임계값
critical_z <- qnorm(alpha)                   # ≈ -1.645

# 문제 5. p-value
p_value <- pnorm(z_stat)                     # ≈ 0.0228

cat('2. 표준오차:', standard_error, '\n')
cat('3. Z-검정통계량:', z_stat, '\n')
cat('4. 임계값:', critical_z, '\n')
cat('5. p-value:', p_value, '\n')

# 문제 6.
if (!is.na(p_value)) {
  if (p_value < alpha) {
    cat('귀무가설을 기각함\n')
  } else {
    cat('귀무가설을 기각하지 못함\n')
  }
}

# 문제 7. 시각화
if (!is.na(critical_z) && !is.na(z_stat)) {
  x <- seq(-4, 4, length.out=500)
  y <- dnorm(x)
  plot(x, y, type='l', lwd=2, main='Left-tailed Z test (alpha = 0.05)',
       xlab='Z', ylab='Density')
  reject_x <- x[x <= critical_z]
  reject_y <- dnorm(reject_x)
  polygon(c(reject_x[1], reject_x, tail(reject_x, 1)),
          c(0, reject_y, 0), col='gray80', border=NA)
  abline(v=critical_z, lty=2)
  abline(v=z_stat, lty=3)
  lines(x, y, lwd=2)
}

# 문제 8. 결과의 의미
# 답: 36개를 조사한 평균이 496mL로 500mL보다 적었고, 이 차이가 우연히 생길 확률은 약 2.3%로
#     기준인 5%보다 낮다. 따라서 이 음료의 실제 평균 용량이 500mL보다 적다고 볼 근거가 충분하다.
#     다만 이는 평균에 대한 결론이며, 모든 제품이 500mL보다 적다는 뜻은 아니다.
