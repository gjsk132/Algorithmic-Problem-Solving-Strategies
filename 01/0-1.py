# 문제 : 록 페스티벌
# 난이도 : 하
# 문제ID : FESTIVAL
# 시간 및 메모리 제한 : 2초 / 64MB

input = open('input.txt').readline

cases = int(input())

# 누적합으로 특정 기간의 합을 쉽게 구할 수 있도록 만들기 >> 누적합을 사용 >> 메모리를 얼마나 사용할까? (어느정도 필요한지 한 번 고려해봐도 좋을둣함)
# O(n^2)으로 계산 가능 >> N는 최대 1,000 >> 1,000,000 >> 2초 안에 실행 가능

def lowest_cost():

    # 기본 조건 입력
    period, team_cnt = map(int, input().split())
    costs = [0]+list(map(int, input().split()))

    # 누적합 계산
    for i in range(period):
        costs[i+1] += costs[i]

    answer = float('inf')

    # 구간합 계산 후 최저 평균 비용 저장
    for s in range(period - team_cnt + 1):
        for e in range(s + team_cnt, period + 1):
            answer = min(answer, float(costs[e]-costs[s])/(e-s))

    return answer

for _ in range(cases):
    print(lowest_cost())