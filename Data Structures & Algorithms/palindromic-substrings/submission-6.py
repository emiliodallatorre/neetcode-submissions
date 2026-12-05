class Solution:
    def countSubstrings(self, s: str) -> int:
        radii: list[int] = [0 for i in range(len(s))]
        radie: list[int] = [0 for i in range(len(s))]
        
        for center in range(len(s)):
            radius: int = 0
            radiue: int = 0

            while 0 <= center - radius and center + radius < len(s) and s[center + radius] == s[center - radius]:
                radius += 1

            while 0 <= center - radiue < len(s) and center + radiue + 1 < len(s) and s[center + radiue + 1] == s[center - radiue]:
                radiue += 1
            
            radii[center] = radius
            radie[center] = radiue * 2
        
        print(radii)
        print(radie)

        result = 0
        for i in range(len(s)):
            result += radii[i]
            result += radie[i] // 2

        return result