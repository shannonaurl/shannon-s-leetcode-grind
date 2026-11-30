class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # len_nums1 = len(nums1)
        # len_nums2 = len(nums2)
        # total = len_nums1 + len_nums2 
 
        # median_pos = (total // 2) + 1 
        # prev = 0 
        # curr = 0 
        # i1, i2 = 0, 0  

        # for i in range(median_pos): 
        #     prev = curr 
        #     if i1 < len_nums1 and (i2 >= len_nums2 or nums1[i1] <= nums2[i2]): 
        #         # converse: i >= len_nums1 or (i2 <=)
        #         curr = nums1[i1]
        #         i1 += 1 
        #     else: 
        #         curr = nums2[i2]
        #         i2 += 1 

        # if total % 2 == 1:
        #     return float(curr)
        # else:
        #     return (prev + curr) / 2.0

        
        # return median_so_far 

        A = nums1 
        B = nums2 
        half = (len(A) + len(B)) // 2 
        total = len(A) + len(B)

        if len(A) > len(B): 
            A, B = B, A 
        
        left, right = 0, len(A) - 1 
        while True: 
            mid = (left + right) // 2
            b_part = half - mid - 2 

            Aleft = A[mid] if mid >= 0 else float("-inf")
            Aright = A[mid + 1] if mid + 1 < len(A) else float("inf")
            Bleft = B[b_part] if b_part >= 0 else float("-inf")
            Bright = B[b_part + 1] if b_part + 1 < len(B) else float("inf")

            if Aleft <= Bright and Bleft <= Aright:  
                if total % 2 == 0: 
                   return (max(Aleft, Bleft) + min(Aright, Bright)) / 2.0 
                else: 
                   return min(Aright, Bright)
            elif Aleft > Bright: 
                right = mid - 1 
            else: 
                left = mid + 1 


            

            
            

            