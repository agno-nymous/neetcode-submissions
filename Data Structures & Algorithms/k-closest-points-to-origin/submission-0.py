class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        import math
        results = []
        for p in points:
            d = p[0]**2 + p[1]**2
            results.append(
                (
                    d, p
                )
            )

        results.sort(key= lambda x: x[0])
        
        return [p for d, p in results[:k]]



        