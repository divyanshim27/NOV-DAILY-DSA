# Palindrome Linked List (LeetCode 234)
class Solution:
    def isPalindrome(self, head) -> bool:
        vals = []
        curr = head
        while curr is not None:
            vals.append(curr.val)
            curr = curr.next

        l, r = 0, len(vals) - 1
        while l < r:
            if vals[l] != vals[r]:
                return False
            l += 1
            r -= 1
        return True
