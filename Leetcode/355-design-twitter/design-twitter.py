import heapq
from collections import defaultdict
class Twitter:

    def __init__(self):
       self.followees = defaultdict(set)
       self.time = 0
       self.user_tweets = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.user_tweets[userId].append([self.time, tweetId])
        self.time += 1

    def getNewsFeed(self, userId: int) -> list[int]:
        result = []

        self.followees[userId].add(userId)

        maxHeap = []
        for user in self.followees[userId]:
            if user in self.user_tweets:
                time, tweet_id = self.user_tweets[user][-1]
                heapq.heappush_max(maxHeap, (time, tweet_id, user, len(self.user_tweets[user]) - 1))

        while maxHeap and len(result) < 10:
            _, tweet_id, user, index = heapq.heappop_max(maxHeap)
            result.append(tweet_id)

            index -= 1
            if index >= 0: 
                new_time, new_tweetid = self.user_tweets[user][index]
                heapq.heappush_max(maxHeap, (new_time, new_tweetid, user, index))

        return result


    def follow(self, followerId: int, followeeId: int) -> None:
        self.followees[followerId].add(followeeId)

        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followees[followerId]: self.followees[followerId].remove(followeeId)


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)