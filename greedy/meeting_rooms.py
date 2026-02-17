
"""
-----------------------------------
1. Meeting Rooms
LeetCode #252
-----------------------------------
"""
# Given an array of meeting time intervals where intervals[i] = [starti, endi], 
# determine if a person could attend all meetings.

def meeting_rooms(intervals):
    sorted_intervals = list(sorted(intervals,key= lambda x:x[0]))
    prev_end = 0
    flag = False
    for start,end in sorted_intervals:
        if(start >= prev_end):
            prev_end = end 
            continue
        else:
            flag = True
            break
    if(flag):
        return False
    return True

# Time: O(n log n)
# Space: O(1)

"""
-----------------------------------
1. Meeting Rooms II
LeetCode #253
-----------------------------------
"""
# Given an array of meeting time intervals intervals where intervals[i] = [starti, endi], 
# return the minimum number of conference rooms required.

def meeting_rooms_2(intervals):
    start = [i[0] for i in intervals]
    end = [i[1] for i in intervals]
    start.sort()
    end.sort()
    # print(start,end)
    i,j = 0,0
    ans,max_rooms = 0,0
    while(i<len(start) and j<len(start)):
        if(start[i] < end[j]):
            max_rooms+=1
            i+=1
        else:
            max_rooms-=1
            j+=1
        ans = max(ans, max_rooms)
    return ans

# Time: O(n log n)
# Space: O(n)