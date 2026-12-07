class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:
            if hamsters[i] == 'H':
                # Prefer placing right (i + 1) to potentially feed i + 2 as well
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    # Bucket is at i + 1, which also feeds i + 2 if i + 2 is 'H'
                    i += 2
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                else:
                    return -1
            i += 1

        return buckets