class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        hashmap = {}
        for pre in prerequisites:
            if pre[0] not in hashmap:
                hashmap[pre[0]] = [pre[1]]
            else:
                hashmap[pre[0]].append(pre[1])
        visitnow = set()
        gcourses = set()
        def dfs(course):
            nonlocal visitnow, gcourses
            if course in visitnow:
                return False
            if course in gcourses or course not in hashmap:
                return True
            visitnow.add(course)
            for c in hashmap.get(course):
                if dfs(c) == False:
                    return False
                gcourses.add(course)
            visitnow.remove(course)
            gcourses.add(course)
            return True

        for key in hashmap:
            if dfs(key) == False:
                return False
        return True