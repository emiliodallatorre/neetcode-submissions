class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins: list[int] = sorted(coins, reverse=True)
        dq: deque = deque([(amount - coin, 1) for coin in coins])
        result: int = -1

        if amount == 0:
            return 0

        seen: set = {amount}

        while dq:
            subt, coll = dq.popleft()

            if subt == 0 and (result < 0 or result > coll):
                result = coll
                break

            opts: list[int] = filter(lambda x: subt >= x, coins)
            
            for opt in opts:
                if (subt - opt) not in seen:
                    seen.add(subt - opt)
                    dq.append((subt - opt, coll + 1))

        return result
