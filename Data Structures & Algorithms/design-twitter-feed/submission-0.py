class Twitter:
    followers: dict[str, set[str]]
    followed: dict[str, set[str]]
    tweets: deque[(int, int)] # tweetId, userId

    def __init__(self):
        self.followers = {}
        self.followed = {}
        self.tweets = deque([])

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.appendleft((tweetId, userId))

    def getNewsFeed(self, userId: int) -> List[int]:
        result: list[int] = []

        for tweet in self.tweets:
            if (userId in self.followed and tweet[1] in self.followed[userId]) or tweet[1] == userId:
                result.append(tweet[0])
                if len(result) == 10:
                    break
        
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.followed:
            self.followed[followerId] = set()
        self.followed[followerId].add(followeeId)

        if followeeId not in self.followers:
            self.followers[followeeId] = set()
        self.followers[followeeId].add(followerId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followers:
            self.followers[followeeId].discard(followerId)
        
        if followerId in self.followed:
            self.followed[followerId].discard(followeeId)
