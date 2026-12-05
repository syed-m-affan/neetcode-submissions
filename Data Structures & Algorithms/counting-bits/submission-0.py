class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []
        for i in range(n+1):
            nB = format(i, 'b')
            count = 0
            for c in nB:
                if c == '1':
                    count = count + 1
            output.append(count)
        return output