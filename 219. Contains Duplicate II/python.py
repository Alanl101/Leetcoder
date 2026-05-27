class Solution:
  def containsNearByDuplicate(self, nums, k):
    seen = {}

    for i in range(len(nums)):
      if nums[i] in seen:
        previous_index = seen[nums[i]]
        if i - previous_index <= k:
          return True

      seen[nums[i]] = i

    return False
