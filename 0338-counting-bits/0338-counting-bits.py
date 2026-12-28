class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = [0] * (n + 1)
        offset = 1  # 1, 2, 4, 8, 16... (작성하신 bit_move 역할)
        
        for i in range(1, n + 1):
            # 다음 2의 거듭제곱 경계에 도달하면 기준점(offset) 갱신
            if offset * 2 == i:
                offset = i
            ans[i] = ans[i - offset] + 1
            
        return ans