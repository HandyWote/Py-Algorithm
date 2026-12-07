class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if "HHH" in 'H' + hamsters + 'H':
            return -1
        return hamsters.count('H') - hamsters.count('H.H')
